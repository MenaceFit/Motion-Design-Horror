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
        y=ton(x,-3.2);q=np.arange(len(y))/SR;y=y*.75+y*np.sin(2*np.pi*62*q)[:,None]*.26;c=np.copy(y)
        for d_,k in((.0041,.30),(.0083,.16)):s=int(d_*SR);c[s:]+=k*c[:-s]
        x=np.tanh(filt(c,95,6800)*2.4)/2.4*1.05+.45*filt(x,1500);rv=.10;g=3
    elif p==G_:y=ton(x,-4.5);s=ton(x,-12);x=np.tanh((.95*y+.75*filt(s,None,700)+.18*x)*2)/1.7;g=4.5;rv=.45
    elif t>30.2 and t<33.5:rv=.10;g=2.5
    else:x=x+.18*filt(x,3200)
    pose(x.astype(np.float32),t,g,0,rv,'voix')
P=lambda n,o=0.:D[n]+o
# --- acte 1 : le temps s'arrete
fx('foule_brouhaha',0,-13,d=.74);fx('course',0,-12,d=.72);fx('ailes_envol',.05,-14,d=.65,pan=.4);boucle('tic_tac',0,.74,-11,a=.01,b=.01)
fx('impact_cinema',.72,-3,d=.55);fx('sub_drop',.74,-7,d=.7);fx('aspiration_silence',.74,-10);fx('acouphene',.85,-27,d=1.6);[tic(1.9+i*1.0,-15-i,i) for i in range(3)]
fx('veste_mouvement',P('fige',.1),-14);[fx('whoosh_baton',P('fige',.25+i*.42),-21,1.2,(-1)**i*.3) for i in range(3)]
fx('fouet_transition',P('croissant'),-15);fx('froissement_tissu',P('croissant',.35),-13);fx('pop',P('croissant',.52),-9);[fx('papier_dechire',P('croissant',1.12+i*.38),-17,1.5,d=.16) for i in range(3)];fx('rebond_cartoon',P('croissant',1.75),-21)
fx('whoosh_grave',P('montres'),-13);[fx('tintement',P('montres',.25+i*.42),-19,1+.12*i,-.5+.25*i) for i in range(5)];[tic(P('montres',.2+i*.25),-17,i) for i in range(8)]
fx('fouet_transition',P('magie'),-14);dong(P('magie',.85),-13,116,3);fx('scintillement',P('magie',1.0),-11);avant('riser_2s',P('magie',2.35),-15,d=1.5);fx('vague_lumiere',P('magie',1.3),-14);fx('klaxon',P('magie',2.36),-19,.7);fx('soupir',P('magie',2.55),-14)
fx('veste_mouvement',P('vide',.1),-13);fx('clic',P('vide',.6),-9);fx('ping_cristal',P('vide',1.25),-14,.8);tic(P('vide',1.6),-9)
fx('whoosh_rapide',P('colis'),-14);[fx('pas_pierre',P('colis',.1+i*.34),-15,1.1,d=.25,a0=.0) for i in range(7)];fx('grincement_corde',P('colis',.4),-20,d=1.6)
fx('soupir',P('oublie',.3),-14);fx('whoosh_grave',P('oublie',.9),-9);boucle('vent_altitude',P('oublie',.9),P('alma'),-18,a=.8,b=.05)
fx('whoosh_grave',P('tour'),-5,1.1);fx('braam',P('tour',.55),-10);avant('riser_2s',P('tour',1.6),-17);fx('fouet_transition',P('tour',1.35),-13);dong(P('tour',1.65),-11,65,3)
fx('whoosh_court',P('alma'),-15);boucle('foule_brouhaha',P('alma'),P('attend'),-27,a=.1,b=.1);fx('clic',P('alma',1.42),-14,1.6);fx('scintillement',P('alma',1.45),-22,1.4);fx('pop',P('alma',2.12),-13)
fx('porte_claque_lourde',P('attend'),-15,.9);[tic(P('attend',.25+i*.62),-13,i) for i in range(3)];[fx('crayon',P('attend',2.15+i*.13),-15,1.5,d=.11,pan=-.5+.12*i) for i in range(9)];fx('whoosh_grave',P('attend',2.1),-10);fx('corbeau',P('attend',3.0),-19,1.1,.5)
fx('veste_mouvement',P('monte',.05),-12);fx('impact_sourd',P('monte',.95),-10);boucle('course',P('monte',1.0),P('pigeon1'),-12,1.1,a=.02,b=.02);avant('cymbale_inversee',P('pigeon1'),-13,d=1.1)
# --- la montee
fx('impact_cinema',P('pigeon1'),-9)
for n,c in(('pigeon1',(.32,.74,1.16)),('pigeon2',(.32,.74,1.16))):
    fx('ailes_envol',P(n),-9,1.15,.3);[(fx('rebond_cartoon',P(n,x),-15,1.1+.12*i,(-1)**i*.35),fx('impact_sourd',P(n,x),-15,1.4),fx('whoosh_court',P(n,x+.05),-13,1+.1*i,(-1)**i*.4)) for i,x in enumerate(c)]
boucle('vent_altitude',P('pigeon1'),P('seul'),-15,a=.05,b=.4);fx('fouet_transition',P('pigeon2'),-13);fx('fouet_transition',P('pigeon3'),-13);fx('rebond_cartoon',P('pigeon3',.38),-7,.8);fx('impact_sourd',P('pigeon3',.38),-9);fx('whoosh_baton',P('pigeon3',.82),-8);fx('ailes_envol',P('pigeon3',.9),-13,1.2)
fx('pierre_eboulement',P('corniche',.10),-14,1.5,d=.8);fx('impact_sourd',P('corniche',.12),-9);fx('impact_sourd',P('corniche',.26),-11,1.2);fx('piece_qui_tombe',P('corniche',.62),-19,.8)
for i,o in enumerate((1.36,1.86,2.46)):fx('metal_choc_lourd',P('seul',o),-13+3*i,.8);fx('impact_sourd',P('seul',o),-10+2*i,.7);fx('engrenage',P('seul',o-.12),-17,.8,d=.5)
fx('vent_doux',P('seul'),-20);fx('bourdon_sombre',P('seul',.9),-13,d=3.5)
# --- la Trotteuse : son tic-tac ne quitte plus la scene
t=P('trotteuse');i=0
while t<P('ouais'):
    if not P('normal')-.05<t<P('attaque')-.1:tic(t,-12 if t<P('rien') else -9,i)
    t+=.25 if t<P('attaque') else .167;i+=1
fx('impact_cinema',P('trotteuse')-.32,-4,d=1.);fx('chaine',P('trotteuse',.05),-8,.7);boucle('engrenage',P('trotteuse'),P('normal'),-17,.8);fx('rugissement',P('trotteuse',1.35),-10,.85);fx('metal_clang',P('trotteuse',1.95),-15,.8);[fx('metal_clang',P('trotteuse',2.2+.35*i),-21,1.5) for i in range(2)]
fx('pulsation_grave',P('retard'),-9);fx('engrenage',P('retard',.3),-14,.7);fx('fouet_transition',P('normal'),-15);fx('froissement_tissu',P('normal',.72),-12);fx('tintement',P('normal',.95),-14)
avant('whoosh_baton',P('attaque',.34),-6);fx('metal_choc_lourd',P('attaque',.34),-3);fx('pierre_eboulement',P('attaque',.34),-9,d=1.);fx('sub_drop',P('attaque',.34),-8);fx('whoosh_rapide',P('attaque',.40),-9)
fx('whoosh_grave',P('vole'),-6,1.3);fx('foule_cri',P('vole'),-30,d=.4) if 0 else None;fx('impact_cinema',P('vole',.52),-3);fx('metal_choc_lourd',P('vole',.52),-6,.9);fx('verre_brise',P('vole',.55),-14);[fx('piece_qui_tombe',P('vole',.75+.13*i),-19,.9+.2*i,(-1)**i*.5) for i in range(3)]
fx('braam',P('rien'),-9,.9);boucle('engrenage',P('rien'),P('ouais'),-16,.7);fx('metal_clang',P('rien',2.2),-13,.7)
fx('froissement_tissu',P('ouais',.1),-12);fx('ping_cristal',P('ouais',.72),-14,1.3)
fx('grincement_corde',P('arrache',.02),-10,1.2,d=.42);fx('raclement',P('arrache',.1),-10,1.3,d=.34);fx('metal_clang',P('arrache',.40),-2,1.15,rev=.35);fx('trait_brulant',P('arrache',.42),-9);fx('sub_drop',P('arrache',.40),-8)
fx('whoosh_baton',P('epee',.06),-5,.85);fx('ping_cristal',P('epee',.32),-6,1.1,rev=.4);fx('metal_clang',P('epee',.32),-15,1.8);avant('riser_2s',P('charge',-.12),-12,d=1.2)
# --- le combat : chaque geste sonne
fx('impact_cinema',P('charge'),-3);fx('sub_drop',P('charge'),-6);boucle('course',P('charge'),P('parade'),-8,1.25,a=.02,b=.02);boucle('raclement',P('charge'),P('parade'),-14,1.8,a=.05,b=.05);[fx('trait_brulant',P('charge',.1+i*.33),-18,1.4) for i in range(3)]
for o,k in((.22,1.),(.70,1.18)):fx('whoosh_baton',P('parade',o-.17),-10,1.1);fx('metal_clang',P('parade',o),-2,k,rev=.25);fx('metal_choc_lourd',P('parade',o),-7,k);fx('trait_brulant',P('parade',o),-14)
fx('raclement',P('glisse',.05),-9,.9,d=.9);fx('whoosh_rapide',P('glisse',.26),-6);fx('metal_clang',P('glisse',.5),-3,1.3);fx('chaine',P('glisse',.55),-11);fx('metal_choc_lourd',P('glisse',.62),-10,1.1)
fx('whoosh_grave',P('saut'),-6,1.5);[fx('whoosh_baton',P('saut',.12+.27*i),-9,1.1+.12*i,(-1)**i*.5) for i in range(4)];fx('impact_sourd',P('saut',1.2),-7)
for i in range(3):fx('whoosh_court',P('eclairs',i*.333),-7,1.2+.1*i,(-1)**i*.5);fx('metal_clang',P('eclairs',i*.333+.08),-4+i,1.2+.18*i,(1-i)*-.4);fx('impact_sourd',P('eclairs',i*.333+.08),-7,1.2)
avant('aspiration_silence',P('coup',.36),-8,d=.36);fx('whoosh_baton',P('coup',.33),-1,.8);fx('metal_clang',P('coup',.40),0,.85,rev=.5);fx('sub_drop',P('coup',.42),-2);fx('coup_de_feu_sec',P('coup',.40),-13)
fx('acouphene',P('pause',.05),-27,d=1.);tic(P('pause',.30),-7,0);tic(P('pause',.78),-7,1);fx('clic',P('pause',1.0),-7,.7)
fx('boum_explosion',P('explose',.08),0);fx('impact_cinema',P('explose',.08),-2);fx('verre_brise',P('explose',.10),-8);fx('metal_choc_lourd',P('explose',.12),-7,.8);[fx('piece_qui_tombe',P('explose',.45+.14*i),-16,.7+.13*i,R.uniform(-.7,.7)) for i in range(9)];[fx('tintement',P('explose',.6+.23*i),-20,.8+.1*i,(-1)**i*.6) for i in range(5)]
# --- la vieille dame
fx('serrure_cle',P('porte',-.18),-12);fx('porte_grince_longue',P('porte',.02),-8,1.15,d=1.3);boucle('vent_doux',P('porte'),P('quelle'),-24,.9,a=.6,b=.6);fx('feu_de_camp',P('porte',.4),-26,d=5.);fx('ping_cristal',P('vieille'),-20,.7)
fx('battement_coeur',P('combien',.2),-10);fx('pulsation_grave',P('soixante',.75),-7);fx('sub_drop',P('soixante',1.0),-9)
fx('bourdon_sombre',P('endormi',.5),-11);fx('whoosh_grave',P('endormi',.7),-13,.8);fx('rugissement',P('endormi',2.2),-20,.42,rev=.6);fx('veste_mouvement',P('quica',.02),-18)
fx('pas_pierre',P('ou',.05),-15,d=.3);avant('riser_4s',P('quelle'),-17,d=2.6);fx('battement_coeur',P('ou',1.9),-8);fx('battement_coeur',P('ou',2.7),-6,1.1)
fx('whoosh_court',P('quelle',.02),-9);fx('ping_cristal',P('quelle',.10),-17,1.5);fx('goutte',P('quelle',.72),-15)
# --- l'oeil
fx('pierre_eboulement',P('oeil',.05),-5,.7);fx('impact_cinema',P('oeil',.02),-5,.8);fx('porte_grince_longue',P('oeil',.75),-6,.5,rev=.4);fx('bourdon_sombre',P('oeil',.3),-7,.8);fx('braam',P('oeil',1.25),-5,.8);fx('sub_drop',P('oeil',1.3),-3);fx('verre_brise',P('oeil',.85),-13,.8);fx('rugissement',P('oeil',1.7),-7,.5,rev=.5);fx('engrenage',P('oeil',2.2),-10,.5);avant('riser_2s',P('midi',.30),-11)
fx('metal_choc_lourd',P('midi',.30),-5,.7);dong(P('midi',.34),-9,58,4.5);fx('pulsation_grave',P('midi',1.2),-8,.8);fx('sub_drop',P('midi',1.45),-5)
fx('fouet_transition',P('oups'),-13);fx('goutte',P('oups',.62),-15,1.2)
z=P('noir');dong(z,1,52,5);fx('impact_cinema',z,-3,.85);tic(z+.45,-4,0);tic(z+.95,-4,1)
# --- musique
v=bus['voix'];env=np.sqrt(np.convolve((v[::48]**2).mean(1),np.ones(120)/120,'same'));parle=np.clip(env/db(-34),0,1);n=len(parle);duck=np.zeros(n);e=0.
for i in range(n):c=parle[min(n-1,i+90)];e+=(c-e)*(.022 if c>e else .0045);duck[i]=e
g1=lambda L:np.interp(np.arange(n)/1000,[a for a,_ in L],[b for _,b in L])
if MA!='-':
    A,B=lit(MA),lit(MB);nor=lambda x:x/np.sqrt(np.sort((x[:len(x)//4800*4800].reshape(-1,4800,2)**2).mean((1,2)))[-60:].mean())*db(-14.5);A,B=nor(A),nor(B)
    def mus(x,t,t1,m0,a=.02,b=.05,lp=None,g=0):y=x[int(m0*SR):int((m0+t1-t)*SR)];y=filt(y,None,lp) if lp else y;pose(fond(y,a,b).astype(np.float32),t,g,0,0,'mus')
    mus(A,0,.76,25.0,.005,.03);mus(A,1.0,5.3,10.,.5,.25,480,-1);mus(A,5.3,34.42,0,.01,.05)                               # la montee de A tombe sur le premier pigeon
    mus(B,35.6,61.62,1.8,1.2,.03);mus(B,62.83,66.2,29.03,.005,1.6);mus(A,65.6,78.85,.2,1.6,.10,900,-1)                      # le drop de B tombe sur la charge (54.70)
    mus(B,79.7,86.78,42.3,.01,.02)
    G=g1([(0,2),(5.3,-1),(18,0),(20.7,1),(20.9,-3),(28,-1),(30,2),(34.4,2),(35.6,-4),(38.8,-2),(46.1,-2),(46.3,1),(48.3,1),(48.5,-3),(53,-2),(54.65,1),(54.7,4),(61.6,4),(62.8,4),(64,-3),(66,-6),(78.8,-5),(79.7,1),(83,3),(83.25,0),(85.6,1),(85.8,-9),(86.7,-4)])
    k=np.interp(np.arange(len(v)),np.arange(n)*48,G-13.*duck);bus['mus']*=(10**(k/20))[:,None].astype(np.float32)
# --- salle, coupures nettes, somme
q=np.arange(int(1.9*SR))/SR;ri=np.stack([R.normal(size=len(q))*np.exp(-q/.42) for _ in range(2)],1);ri=filt(ri,180,5200);ri/=np.sqrt((ri**2).sum(0));rev=np.stack([fftconvolve(bus['rev'][:,c],ri[:,c])[:len(v)] for c in(0,1)],1)*.9
k=np.interp(np.arange(len(v)),np.arange(n)*48,-7.5*duck);y=bus['sfx']*(10**((k-4)/20))[:,None]+rev*db(-5);tt=np.arange(len(v))/SR
for a,b in((61.56,61.64),(P('charge')-.13,P('charge')-.005)):y*=(1-.94*((tt>a)&(tt<b)))[:,None]                      # le vide juste avant le choc
y=y+v*db(3.5)+bus['mus'];y=y[:N].astype(np.float64);y=fond(y,.002,.18);niv=np.sqrt((y**2).mean());y=np.tanh(y*1.15)/1.15
sf.write(OUT,y/max(1,np.abs(y).max()/.98),SR,subtype='PCM_24')
r=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
if MA!='-':
    for p,a,b,t,s in VOIX:print(f'{t:6.2f} voix/musique {r(v*db(3.5),t,t+b-a)-r(bus["mus"],t,t+b-a):5.1f} dB  voix/bruits {r(v*db(3.5),t,t+b-a)-r(bus["sfx"]*db(-7),t,t+b-a):5.1f}',s[0][1])
