"""Bande-son de « Sans aiguilles » : voix, bruitages du pack et musique fournie, sur la grille de blender/aiguille_texte.py.
python aiguille.py <dossier des prises> <musique A lente .wav> <musique B .wav> sortie.wav     (musiques = '-' : version sans musique)"""
import sys,os,glob,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt,fftconvolve
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI+'/../../blender')
from aiguille_texte import VOIX,PLANS,FIN,T_,G_
PR,MA,MB,OUT=sys.argv[1:5];SR=48000;N=int(FIN*SR);D=dict(PLANS);R=np.random.default_rng(12)
db=lambda x:10**(x/20);bus={k:np.zeros((N+SR*6,2),np.float32) for k in('voix','sfx','mus','rev')}
def lit(p):
    x,s=sf.read(p,dtype='float32',always_2d=True);x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]
    return x if s==SR else librosa.resample(x.T,orig_sr=s,target_sr=SR).T
def filt(x,a=None,b=None):
    if a:x=sosfilt(butter(2,a,'high',fs=SR,output='sos'),x,axis=0)
    if b:x=sosfilt(butter(2,b,'low',fs=SR,output='sos'),x,axis=0)
    return x
def fond(x,a,b):n=len(x);e=np.ones(n);i,j=min(n,int(a*SR)),min(n,int(b*SR));e[:i]*=np.linspace(0,1,i);e[n-j:]*=np.linspace(1,0,j);return x*e[:,None]
def pose(x,t,g=0.,pan=0.,rev=0.,b='sfx'):
    i=int(t*SR);k=max(0,-i);x=x[k:];i=max(0,i);x=x[:max(0,len(bus[b])-i)]*db(g)*np.float32([min(1,1-pan),min(1,1+pan)]);bus[b][i:i+len(x)]+=x
    if rev:bus['rev'][i:i+len(x)]+=x*rev
C={};F={os.path.basename(p)[:-4]:p for p in glob.glob(ICI+'/../sorties/pack_sfx/*/*.wav')}
def son(n,k=1.,d=None,a0=0.):
    c=(n,k)
    if c not in C:
        x=lit(F[n]);x=x/max(1e-6,np.abs(x).max());C[c]=x if k==1 else librosa.resample(x.T,orig_sr=SR,target_sr=int(SR/k)).T
    x=C[c][int(a0*SR):];return x if d is None else fond(x[:int(d*SR)],.004,min(.12,d/3))
def fx(n,t,g=0.,k=1.,pan=0.,rev=.12,d=None,a0=0.):pose(son(n,k,d,a0),t,g,pan,rev)
def avant(n,t,g=0.,k=1.,d=None):x=son(n,k);d=min(d or 99,len(x)/SR);pose(fond(x[len(x)-int(d*SR):],.05,.002),t-d,g,0,.1)     # finit pile a t
def boucle(n,t0,t1,g,k=1.,pan=0.,a=.3,b=.3):x=son(n,k);m=int((t1-t0)*SR);x=np.tile(x,(m//len(x)+1,1))[:m];pose(fond(x,a,b),t0,g,pan,0)
def tic(t,g,i=0):n=int(.09*SR);q=np.arange(n)/SR;f=(2150,1620)[i%2];x=(np.sin(2*np.pi*f*q)*np.exp(-q/.010)+.5*np.sin(2*np.pi*f*2.7*q)*np.exp(-q/.005)+.35*R.normal(size=n)*np.exp(-q/.002));pose(np.stack([x,x],1).astype(np.float32),t,g,(.25,-.25)[i%2],.35)
def dong(t,g,f=58.,d=5.):
    q=np.arange(int(d*SR))/SR;x=sum(a*np.sin(2*np.pi*f*h*q+i)*np.exp(-q/(d*.42/h**.55)) for i,(h,a) in enumerate(((1,1),(2,.8),(2.4,.55),(3,.5),(4,.45),(5.33,.3),(6.7,.2),(8.2,.12))));x=np.tanh(x*.7);x*=np.clip(q/.003,0,1)*np.clip((d-q)/.4,0,1);pose(np.stack([x,np.roll(x,190)],1).astype(np.float32),t,g,0,.5)
# --- voix
def ton(x,n,form=1.):return np.stack([librosa.effects.pitch_shift(x[:,0],sr=SR,n_steps=n,n_fft=2048,hop_length=256)]*2,1).astype(np.float32)
PRI={}
for p,a,b,t,_ in VOIX:
    if p not in PRI:PRI[p]=lit(f'{PR}/{p}.wav')
    x=fond(PRI[p][int(max(0,a-.02)*SR):int((b+.10)*SR)],.012,.06);act=np.abs(x[:,0])>.02;x=x/np.sqrt((x[act,0]**2).mean())*db(-19.5);x=filt(x,75);g=0;rv=.02
    if p==T_:                                                                            # mecanique : grave, metal, denture
        y=ton(x,-2.4);q=np.arange(len(y))/SR;y=y*.75+y*np.sin(2*np.pi*62*q)[:,None]*.26;c=np.copy(y)
        for d_,k in((.0041,.30),(.0083,.16)):s=int(d_*SR);c[s:]+=k*c[:-s]
        x=np.tanh(filt(c,95,6800)*2.4)/2.4*1.05+.45*filt(x,1500);rv=.10;g=4.5
    elif p==G_:y=ton(x,-4.5);s=ton(x,-12);x=np.tanh((1.0*y+.50*filt(s,None,500)+.30*filt(x,900))*1.6)/1.5;g=7.5;rv=.16
    elif t>29.9 and t<32.9:rv=.10;g=2.5
    else:x=x+.18*filt(x,3200)
    pose(x.astype(np.float32),t,g,0,rv,'voix')
P=lambda n,o=0.:D[n]+o
# --- ouverture : un evenement par coupe
def cut(n,g=-12,k=1.,q='fouet_transition',pan=0):fx(q,P(n,-.09),g,k,pan)
fx('rugissement',0,-3,1.05,d=1.05);fx('impact_cinema',0,-6,d=.8);boucle('course',0,1.0,-12,1.25,a=.01,b=.05);fx('foule_cri',.05,-15,d=.9);avant('whoosh_grave',1.06,-3,1.2,d=.7);fx('sub_drop',.0,-8,d=.9)
cut('voisine',-9);fx('ailes_envol',P('voisine'),-10,1.2);fx('whoosh_rapide',P('voisine',.12),-9)
cut('lune',-10,.9);fx('sub_drop',P('lune'),-8);fx('grincement_corde',P('lune',.05),-7,.8,d=.9);fx('scintillement',P('lune',.1),-15,.8);fx('whoosh_grave',P('lune2'),-7,.8);fx('braam',P('lune2',.05),-13,.9,d=1.);fx('cloche_grave',P('lune2',.3),-17,1.2)
cut('gele',-10,1.1);fx('impact_sourd',P('gele',.34),-3);fx('verre_brise',P('gele',.34),-6,1.2);[fx('ping_cristal',P('gele',.36+.09*i),-12,.8+.12*i,(-1)**i*.5) for i in range(7)];fx('whoosh_rapide',P('gele',.4),-7);[fx('ping_cristal',P('gele2',.04+.13*i),-13,1.0+.1*i,-.6+.17*i) for i in range(7)];fx('verre_brise',P('gele2',.05),-13,1.5)
cut('cadran',-13);fx('whoosh_grave',P('cadran'),-9);boucle('engrenage',P('cadran'),P('envol'),-19,.8,a=.05,b=.05);[tic(P('cadran',.4*(i+1)),-3,i) for i in range(3)];[tic(P('minuit',.10+.10*i),-8+i*.6,i) for i in range(5)];avant('riser_2s',P('minuit',.62),-8,d=1.6);dong(P('minuit',.62),-6,87,2.6);fx('impact_cinema',P('minuit',.62),-3);fx('vague_lumiere',P('minuit',.62),-8)
[cut(n,-9,k) for n,k in(('envol',1.1),('fleurs',.95),('maisons',.85))];fx('boum_explosion',P('envol'),-7,1.3);[fx('whoosh_court',P('envol',.05+.1*i),-9,1.1+.1*i,(-1)**i*.5) for i in range(4)];[fx('pop',P('fleurs',.03+.07*i),-8,.75+.09*i,(-1)**i*.5) for i in range(7)];fx('pierre_eboulement',P('maisons'),-7,1.1,d=1.);fx('whoosh_grave',P('maisons',.1),-6);fx('rugissement',P('maisons',.35),-14,1.2,d=.6)
cut('moi',-10);fx('rebond_cartoon',P('moi',.45),-18,1.2)
fx('raclement_gorge',P('essaie',.03),-9,1.3,d=.36);fx('grincement_corde',P('essaie',.0),-12,1.4,d=.38);fx('pop',P('essaie',.40),-5,.7);fx('soupir',P('essaie',.62),-10)
cut('vide',-13);[tic(P('vide',.05+i*.09),-10-i*2,i) for i in range(3)];fx('piece_qui_tombe',P('vide',.42),-9,.8);fx('piece_qui_tombe',P('vide',.62),-12,1.2)
cut('colis',-10);[fx('pas_pierre',P('colis',.05+i*.185),-11,1.2,d=.2) for i in range(8)];fx('rugissement',P('colis',.1),-13,1.1,d=.8);fx('whoosh_rapide',P('colis',.55),-10);fx('ping_cristal',P('colis',.55),-17,1.3)
cut('stop',-12);boucle('foule_brouhaha',P('stop'),P('stop',.87),-10,a=.1,b=.01);fx('ailes_envol',P('stop',.1),-13,.8,d=.76);fx('rugissement',P('stop',.2),-14,.9,d=.66);boucle('tic_tac',P('stop'),P('stop',.87),-11,a=.05,b=.005);avant('cymbale_inversee',P('stop',.87),-9,d=.8)
fx('coup_double',P('stop',.87),-6,.8,d=.5);fx('aspiration_silence',P('stop',.90),-9);fx('acouphene',P('stop',.95),-25,d=1.4)
[fx('whoosh_court',P('quoi',.30*i),-17,1.5,(-1)**i*.4) for i in range(1,4)];fx('rebond_cartoon',P('quoi',.60),-13,1.5);tic(P('quoi',.9),-12,0);fx('clic',P('quoi',1.05),-9,1.2)
# --- le temps est arrete
fx('impact_cinema',P('fige'),-5);fx('pop',P('fige',.28),-9,.8);[fx('whoosh_baton',P('fige',.5+i*.22),-19,1.3,(-1)**i*.3) for i in range(3)]
cut('croissant');fx('pop',P('croissant',.26),-8);[fx('papier_dechire',P('croissant',.63+i*.22),-15,1.5,d=.15) for i in range(3)]
cut('tour',-9,.9);fx('whoosh_grave',P('tour'),-6,1.1);fx('braam',P('tour',.40),-11);fx('fouet_transition',P('tour',1.02),-13);dong(P('tour',1.24),-10,65,2.5)
cut('attend',-12);fx('whoosh_grave',P('attend',.05),-9);[fx('crayon',P('attend',.12+i*.10),-12,1.5,d=.1,pan=-.6+.12*i) for i in range(11)];fx('corbeau',P('attend',1.1),-18,1.1,.5)
cut('almahaut',-9,1.1);fx('vent_altitude',P('almahaut'),-14,d=1.);avant('whoosh_rapide',P('almahaut',.85),-9);fx('pop',P('alma'),-12);fx('scintillement',P('alma',.1),-20,1.4);cut('alma2',-15,1.3);fx('clic',P('alma2',.95),-10,1.6)
cut('monte',-9);boucle('course',P('monte'),P('dos'),-7,1.2,a=.02,b=.02);avant('cymbale_inversee',P('dos'),-11,d=.8)
# --- la montee
boucle('vent_altitude',P('dos'),P('seul'),-15,a=.05,b=.4);cut('dos',-9);fx('impact_cinema',P('dos'),-9);[(fx('rebond_cartoon',P('dos',.13+i*.325),-15,1.+.08*i,(-1)**i*.35),fx('impact_sourd',P('dos',.13+i*.325),-10,1.3)) for i in range(5)]
cut('msaut',-9);[(fx('whoosh_grave',P('msaut',.04+.62*i),-9,1.3),fx('impact_sourd',P('msaut',.60+.62*i),-7,1.1),fx('raclement',P('msaut',.60+.62*i),-17,1.4,d=.2)) for i in range(2)]
cut('dame',-10);fx('rebond_cartoon',P('dame',.28),-6,.8);fx('impact_sourd',P('dame',.28),-9);fx('whoosh_baton',P('dame',.61),-8);fx('ailes_envol',P('dame',.67),-14,1.2)
fx('impact_sourd',P('corniche',.08),-7);fx('impact_sourd',P('corniche',.16),-9,1.2);fx('piece_qui_tombe',P('corniche',.39),-17,.8)
for i,o in enumerate((.45,.78,1.18)):fx('metal_choc_lourd',P('seul',o-.05),-12+3*i,.8);fx('impact_sourd',P('seul',o-.05),-9+2*i,.7);fx('engrenage',P('seul',o-.12),-17,.8,d=.4)
fx('bourdon_sombre',P('seul',.4),-13,d=3.);[tic(P('derriere',.25+i*.25),-16+i*1.6,i) for i in range(5)];fx('chaine',P('derriere',.35),-14,.6);fx('metal_clang',P('derriere',1.0),-15,.6);fx('whoosh_court',P('derriere',1.22),-9,1.3);avant('riser_2s',P('trotteuse'),-13,d=1.3)
# --- la Trotteuse : son tic-tac ne quitte plus la scene
t=P('trotteuse');i=0
while t<P('ouais'):
    if not P('normal')-.05<t<P('attaque')-.1:tic(t,-12 if t<P('rien') else -9,i)
    t+=.25 if t<P('attaque') else .167;i+=1
fx('impact_cinema',P('trotteuse',-.02),-3,d=1.);fx('chaine',P('trotteuse',.05),-8,.7);boucle('engrenage',P('trotteuse'),P('normal'),-17,.8);fx('rugissement',P('trotteuse',.75),-8,.85);cut('mange',-10);[(fx('metal_clang',P('mange',.65+.9*i),-11,.75),fx('impact_sourd',P('mange',.65+.9*i),-9)) for i in range(2)];[fx('tintement',P('mange',.1+.3*i),-17,.9+.1*i,(-1)**i*.5) for i in range(5)]
fx('pulsation_grave',P('retard'),-9);fx('engrenage',P('retard',.3),-14,.7);fx('fouet_transition',P('normal'),-15);fx('froissement_tissu',P('normal',.72),-12);fx('tintement',P('normal',.95),-14)
avant('whoosh_baton',P('attaque',.34),-6);fx('metal_choc_lourd',P('attaque',.34),-3);fx('pierre_eboulement',P('attaque',.34),-9,d=1.);fx('sub_drop',P('attaque',.34),-8);fx('whoosh_rapide',P('attaque',.40),-9)
fx('whoosh_grave',P('vole'),-6,1.3);fx('impact_cinema',P('vole',.52),-3);fx('metal_choc_lourd',P('vole',.52),-6,.9);fx('verre_brise',P('vole',.55),-14);[fx('piece_qui_tombe',P('vole',.75+.13*i),-19,.9+.2*i,(-1)**i*.5) for i in range(3)]
fx('braam',P('vole',.45),-14,1.1,d=.35);boucle('engrenage',P('rien'),P('ouais'),-22,.7);fx('metal_clang',P('rien',1.15),-11,.7);[fx('whoosh_court',P('peur',.29*i),-14,1.4+.1*i,(-1)**i*.4) for i in range(3)];fx('goutte',P('peur',.35),-13);tic(P('peur',.87),-7,0)
fx('froissement_tissu',P('ouais',.1),-12);fx('ping_cristal',P('ouais',.72),-14,1.3)
fx('grincement_corde',P('arrache',.02),-10,1.2,d=.42);fx('raclement',P('arrache',.1),-10,1.3,d=.34);fx('metal_clang',P('arrache',.40),-2,1.15,rev=.35);fx('trait_brulant',P('arrache',.42),-9);fx('sub_drop',P('arrache',.40),-8)
fx('whoosh_baton',P('epee',.06),-5,.85);fx('ping_cristal',P('epee',.32),-6,1.1,rev=.4);fx('metal_clang',P('epee',.32),-15,1.8);avant('riser_2s',P('charge',-.12),-12,d=1.2)
# --- le combat : chaque geste sonne
fx('impact_cinema',P('charge'),-3);fx('sub_drop',P('charge'),-6);boucle('course',P('charge'),P('parade'),-8,1.25,a=.02,b=.02);boucle('raclement',P('charge'),P('parade'),-14,1.8,a=.05,b=.05);[fx('trait_brulant',P('charge',.1+i*.33),-18,1.4) for i in range(3)]
for o,k in((.22,1.),(.70,1.18)):fx('whoosh_baton',P('parade',o-.17),-10,1.1);fx('metal_clang',P('parade',o),-2,k,rev=.25);fx('metal_choc_lourd',P('parade',o),-7,k);fx('trait_brulant',P('parade',o),-14)
fx('raclement',P('glisse',.05),-9,.9,d=.9);fx('whoosh_rapide',P('glisse',.26),-6);fx('metal_clang',P('glisse',.5),-3,1.3);fx('chaine',P('glisse',.55),-11);fx('metal_choc_lourd',P('glisse',.62),-10,1.1)
fx('whoosh_grave',P('saut'),-6,1.5);[fx('whoosh_baton',P('saut',.12+.27*i),-9,1.1+.12*i,(-1)**i*.5) for i in range(4)];fx('impact_sourd',P('saut',1.2),-7)
for i in range(3):fx('whoosh_court',P('eclairs',i*.333),-7,1.2+.1*i,(-1)**i*.5);fx('metal_clang',P('eclairs',i*.333+.08),-4+i,1.2+.18*i,(1-i)*-.4);fx('impact_sourd',P('eclairs',i*.333+.08),-7,1.2)
avant('aspiration_silence',P('coup',.45),-8,d=.4);fx('whoosh_baton',P('coup',.42),-1,.8);fx('metal_clang',P('coup',.50),0,.85,rev=.5);fx('sub_drop',P('coup',.52),-2);fx('coup_de_feu_sec',P('coup',.50),-13)
fx('acouphene',P('pause',.05),-27,d=1.);tic(P('pause',.30),-7,0);tic(P('pause',.78),-7,1);fx('clic',P('pause',.95),-7,.7)
fx('boum_explosion',P('explose',.08),0);fx('impact_cinema',P('explose',.08),-2);fx('verre_brise',P('explose',.10),-8);fx('metal_choc_lourd',P('explose',.12),-7,.8);[fx('piece_qui_tombe',P('explose',.45+.14*i),-16,.7+.13*i,R.uniform(-.7,.7)) for i in range(9)];[fx('tintement',P('explose',.6+.23*i),-20,.8+.1*i,(-1)**i*.6) for i in range(5)]
# --- la vieille dame
fx('serrure_cle',P('porte',-.18),-12);fx('porte_grince_longue',P('porte',.02),-8,1.15,d=1.3);boucle('vent_doux',P('porte'),P('quelle'),-24,.9,a=.6,b=.6);fx('feu_de_camp',P('porte',.4),-26,d=5.);fx('ping_cristal',P('vieille'),-20,.7)
fx('battement_coeur',P('combien',.2),-10);fx('pulsation_grave',P('soixante',.75),-7);fx('sub_drop',P('soixante',1.0),-9)
fx('bourdon_sombre',P('endormi',.5),-11);fx('whoosh_grave',P('paupiere'),-7,.7);fx('sub_drop',P('paupiere'),-6);fx('rugissement',P('paupiere',.35),-13,.42,rev=.6);fx('battement_coeur',P('paupiere',.9),-7,.7);fx('trait_brulant',P('aigu',.05),-17,.8);fx('ping_cristal',P('aigu',.1),-12,.8,rev=.5);fx('whoosh_baton',P('aigu',.35),-13,.7);fx('veste_mouvement',P('quica',.02),-18)
avant('riser_4s',P('quelle'),-17,d=2.6);fx('battement_coeur',P('ou',.15),-8);fx('battement_coeur',P('ou',.85),-6,1.1)
fx('whoosh_court',P('quelle',.02),-9);fx('ping_cristal',P('quelle',.10),-17,1.5);fx('goutte',P('quelle',.72),-15)
# --- l'oeil
fx('pierre_eboulement',P('oeil',.05),-5,.7);fx('impact_cinema',P('oeil',.02),-5,.8);fx('porte_grince_longue',P('oeil',.59),-6,.5,rev=.4);fx('bourdon_sombre',P('oeil',.2),-8,.8);fx('braam',P('oeil',.90),-5,.8);fx('sub_drop',P('oeil',1.0),-3);fx('verre_brise',P('oeil',.67),-13,.8);fx('rugissement',P('oeil',1.34),-7,.5,rev=.5);avant('riser_2s',P('midi',.27),-11)
fx('metal_choc_lourd',P('midi',.27),-5,.7);dong(P('midi',.30),-14,58,2.2);fx('sub_drop',P('midi',1.29),-13)
fx('fouet_transition',P('oups'),-13);fx('goutte',P('oups',.52),-15,1.2)
z=P('noir');dong(z,1,52,5);fx('impact_cinema',z,-3,.85);tic(z+.45,-4,0);tic(z+.95,-4,1)
# --- musique
v=bus['voix'];env=np.sqrt(np.convolve((v[::48]**2).mean(1),np.ones(120)/120,'same'));parle=np.clip(env/db(-34),0,1);n=len(parle);duck=np.zeros(n);e=0.
for i in range(n):c=parle[min(n-1,i+90)];e+=(c-e)*(.022 if c>e else .0045);duck[i]=e
g1=lambda L:np.interp(np.arange(n)/1000,[a for a,_ in L],[b for _,b in L])
if MA!='-':
    A,B=lit(MA),lit(MB);nor=lambda x:x/np.sqrt(np.sort((x[:len(x)//4800*4800].reshape(-1,4800,2)**2).mean((1,2)))[-60:].mean())*db(-14.5);A,B=nor(A),nor(B)
    def mus(x,t,t1,m0,a=.02,b=.05,lp=None,g=0):y=x[int(m0*SR):int((m0+t1-t)*SR)];y=filt(y,None,lp) if lp else y;pose(fond(y,a,b).astype(np.float32),t,g,0,0,'mus')
    mus(B,0,15.87,27.17,.003,.01);mus(B,15.87,18.13,43.04,.01,.02,700,-3);mus(B,18.13,32.96,45.30,.002,.10)             # 15.87 : la musique s'arrete avec le temps ; 18.13 : son drop
    mus(B,33.0,58.0,2.15,.4,.02);mus(B,59.05,62.4,28.2,.005,1.5);mus(A,61.4,74.1,.2,1.3,.10,1400,0)                      # second drop : la charge (51.77)
    mus(B,74.15,80.2,44.63,.01,.02)                                                                                         # dernier drop : l'oeil s'ouvre
    G=g1([(0,5),(15.85,5),(15.9,-2),(18.1,0),(18.13,5),(19.9,4.5),(20.3,1.5),(24,2),(27.8,3.5),(28.7,6),(32.9,6),(33.0,0),(42,1),(43.9,2),(51.6,3),(51.77,6.5),(57.9,6.5),(59,6),(60.5,1),(62,-1),(74,0),(74.15,4),(76.6,6),(76.85,-5),(78.95,-5),(79.1,4),(79.3,0),(80.1,2)])
    k=np.interp(np.arange(len(v)),np.arange(n)*48,G-12.5*duck);bus['mus']*=(10**(k/20))[:,None].astype(np.float32)
# --- salle, coupures nettes, somme
q=np.arange(int(1.9*SR))/SR;ri=np.stack([R.normal(size=len(q))*np.exp(-q/.42) for _ in range(2)],1);ri=filt(ri,180,5200);ri/=np.sqrt((ri**2).sum(0));rev=np.stack([fftconvolve(bus['rev'][:,c],ri[:,c])[:len(v)] for c in(0,1)],1)*.9
k=np.interp(np.arange(len(v)),np.arange(n)*48,-7.5*duck);y=bus['sfx']*(10**((k-4)/20))[:,None]+rev*db(-5);tt=np.arange(len(v))/SR
for a,b in((P('explose',-.03),P('explose',.05)),(P('charge')-.13,P('charge')-.005)):y*=(1-.94*((tt>a)&(tt<b)))[:,None]                      # le vide juste avant le choc
y=y+v*db(4.5)+bus['mus'];y=y[:N].astype(np.float64);y*=(10**(np.interp(np.arange(N)/SR,(0,15.8,15.9,18.1,18.13,32.8,33.2,43.8,44,51.6,51.77,59.4,60.5,74.1,74.2,76.6,76.9),(4,4,2,2,3.5,3,1.5,1.5,1,1,-2,-2,1.5,1.5,-1,-1,1))/20))[:,None];y=fond(y,.002,.18);niv=np.sqrt((y**2).mean());y=np.tanh(y*1.15)/1.15
sf.write(OUT,y/max(1,np.abs(y).max()/.98),SR,subtype='PCM_24')
r=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
if MA!='-':
    for p,a,b,t,s in VOIX:print(f'{t:6.2f} voix/musique {r(v*db(4.5),t,t+b-a)-r(bus["mus"],t,t+b-a):5.1f} dB  voix/bruits {r(v*db(4.5),t,t+b-a)-r(bus["sfx"]*db(-7),t,t+b-a):5.1f}',s[0][1])
