"""Marionnettes de laine et de feutre, faites pour une animation image par image (12 poses par seconde).
Rien n'est mis en cle : chaque pose reconstruit bras, jambes, sourcils, bouche et larmes. Unites : metres ; face vers -Y ; tete en rayons de tete."""
from base import *
D3=lambda g,p,r=(0,0,0):((g[0]@rot(*r).T if any(r) else g[0])+np.array(p,float),g[1]@rot(*r).T if any(r) else g[1],g[2])
def surf(az,el,k=1.):return np.stack([np.sin(az)*np.cos(el)*k,-.96*np.cos(az)*np.cos(el)*k,.95*np.sin(el)*k],-1)
def laine(c,e=5.,sh=.5):return mat(c,.9,'maille',e,.6,.22,sheen=sh)
def feutre(c,sh=.6,e=5.):return mat(c,.95,'grain',e,.55,.22,sheen=sh)
class Tige:
    """tube souple dont les points changent a chaque pose"""
    def __init__(s,nom,m,n=13,c=9,parent=None):
        s.n,s.c=n,c;me=s.me=D.meshes.new(nom);nv=(n+4)*c;F=[(i*c+j,i*c+(j+1)%c,(i+1)*c+(j+1)%c,(i+1)*c+j) for i in range(n+3) for j in range(c)];me.from_pydata([(0,0,0)]*nv,[],F);me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.attributes.new('v','FLOAT','POINT').data.foreach_set('value',np.ones(nv,np.float32));me.materials.append(m);s.o=D.objects.new(nom,me);COL.objects.link(s.o);s.o.parent=parent
    def met(s,P,R,brut=False):
        P=np.array(P,float)
        if not brut:P=courbe(*P,n=12)
        d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,d[-1],s.n);P=np.stack([np.interp(u,d,P[:,k]) for k in range(3)],1);R=np.interp(np.linspace(0,1,s.n),np.linspace(0,1,len(R)),R) if np.ndim(R) else R
        s.me.vertices.foreach_set('co',tube(P,R,s.c)[0].astype(np.float32).ravel());s.me.update()
class Tache:
    """pastille epousant la tete (bouche ouverte, langue, joue)"""
    def __init__(s,nom,m,parent):
        s.k,s.a=5,28;F=[(0,1+(j+1)%s.a,1+j) for j in range(s.a)]+[(1+i*s.a+j,1+i*s.a+(j+1)%s.a,1+(i+1)*s.a+(j+1)%s.a,1+(i+1)*s.a+j) for i in range(s.k-1) for j in range(s.a)];n=1+s.k*s.a;me=s.me=D.meshes.new(nom);me.from_pydata([(0,0,0)]*n,[],F);me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.attributes.new('v','FLOAT','POINT').data.foreach_set('value',np.ones(n,np.float32));me.materials.append(m);s.o=D.objects.new(nom,me);COL.objects.link(s.o);s.o.parent=parent
    def met(s,az,el,rx,ry,k=1.01,bomb=.0,haut=0,coupe=None):
        a=np.linspace(0,2*PI,s.a,endpoint=False);r=np.r_[0,np.repeat(np.linspace(1/s.k,1,s.k),s.a)];a=np.r_[0,np.tile(a,s.k)];x,z=r*np.cos(a),r*np.sin(a)
        if haut:z=np.where(z>0,z*(1-haut),z)
        s.me.vertices.foreach_set('co',surf(az+x*rx/max(.3,math.cos(el)),el+z*ry,k+bomb*(1-r**2)).astype(np.float32).ravel());s.me.update()
BL=lambda:mat('#fbf6ea',.10,coat=1,spec=.6);EAU=lambda:mat('#c9ecf6',.03,coat=1,spec=1,trans=.75)
class Poupee:
    """st : reglages du corps. h=(jambe, corps, rayon tete) ; larg=(epaule, bas) ; bras=(longueur, rayon)"""
    def __init__(s,nom,h,larg,bras,peau,habit,jambe,pied,iris='#3b2416',oeil=.30,coif=None,plus=None,main='mitaine',jupe=False,joue='#d9846e',sourc='#3a2218',lev='#7a2c2c',nez=.10,cerne=None):
        s.nom=nom;s.h,s.larg,s.br=h,larg,bras;s.root=vide(nom);s.corps=vide(nom+'c',s.root,(0,0,h[0]));s.te=vide(nom+'t',s.corps,(0,0,h[1]));s.cr=vide(nom+'h',s.te,(0,0,h[2]*.86));s.cr.scale=(h[2],)*3;s.jupe=jupe;s.oeil=oeil;s.Pe=P=mat(peau,.62,'grain',4.,.22,.07,sss=.14,spec=.35,sheen=.15);s.gros=main
        Ha=laine(*habit) if isinstance(habit,tuple) else laine(habit);s.Ha=Ha;Ja=laine(jambe,7);Pi=feutre(pied)
        # corps : cloche de laine
        a,b=larg;H=h[1];z=np.linspace(0,1,16);r=np.interp(z,[0,.06,.35,.75,.93,1],[b*.90,b,b*.98,a*.98,a*.62,a*.30]);V,N,F=lathe([(0,.0)]+[(x,q*H) for x,q in zip(r,z)]+[(0,H)],36);V=V*[1,.80,1];V=V+N*(.010*bruit(V,5,2,3))[:,None];B=Bati();B.met((V,lisse(V,F),F),Ha,v=0)
        if not jupe:
            t=np.linspace(0,2*PI,41);B.met(tube(np.stack([b*1.0*np.cos(t),b*.8*np.sin(t),0*t+.02],1),.022,8,False),Ha,v=0,c=.82)
        B.met(tube([(a*.34*math.cos(t),a*.30*math.sin(t),H*.985) for t in np.linspace(0,2*PI,25)],.026,8,False),Ha,v=0,c=.82)
        if plus:plus(B,s)
        B.fin(nom+'_corps',s.corps);B=Bati();B.met(cyl(h[2]*.30,h[2]*.30,h[2]*.5,16,.005),P,(0,0,-.03),v=0);B.fin(nom+'_cou',s.te)
        # tete
        B=Bati();V,N,F=sph(1,48,(1,.96,.95));V=V+N*(.012*bruit(V,1.6,2,1))[:,None];B.met((V,lisse(V,F),F),P,v=0)
        for q in(-1,1):B.met(sph(.17,14,(.5,.8,1.15)),P,(q*.99,.05,-.06),v=0);B.met(sph(.09,10,(.5,.6,1.1)),P,(q*1.05,-.03,-.06),v=0,c=.72)
        B.met(sph(nez,16,(1.1,.8,.9)),P,tuple(surf(np.array(0.),np.array(-.14),1.03)),v=0,c=.93)
        if coif:coif(B)
        B.fin(nom+'_tete',s.cr);s.yeux=[];ce=oeil;Ir=mat(iris,.10,coat=1,spec=.8);No=mat('#0a0709',.06,coat=1)
        for q in(-1,1):
            az,el=q*.40,.10;o=vide(nom+'o%d'%q,s.cr,tuple(surf(np.array(az),np.array(el),.90)));o.rotation_euler=(-el*.6,0,az*.82);B=Bati();B.met(sph(ce,36,(1,.56,1.12)),BL(),v=0);B.met(tube([(math.cos(t)*ce*1.03,-.02,math.sin(t)*ce*1.15) for t in np.linspace(0,2*PI,33)],ce*.10,8,False),P,v=0,c=.55 if cerne else .80);B.fin(nom+'_o',o)
            pu=vide(nom+'p%d'%q,o);B=Bati();B.met(sph(1,24,(1,.34,1.06)),Ir,v=0);B.met(sph(.62,20,(1,.36,1.06)),No,(0,-.17,0),v=0);B.met(sph(.24,12,(1,.5,1)),lum('#ffffff',3.2,True),(-.36,-.34,.40),v=0);B.met(sph(.11,8,(1,.5,1)),lum('#ffffff',2.2,True),(.36,-.33,-.36),v=0);B.fin(nom+'_pu',pu);pa=[]
            for sg in(1,-1):
                g=vide(nom+'pa',o);V,N,F=sph(ce*1.09,32,(1,.74,1.10));k=[i for i,f in enumerate(F) if V[f][:,2].min()>-.02];B=Bati();B.met((V*[1,1,sg],N*[1,1,sg],F[k] if sg>0 else F[k][:,::-1]),P,v=0,c=.90 if not cerne else .74);B.fin(nom+'_pa',g);pa.append(g)
            s.yeux.append((o,pu,pa))
        So=feutre(sourc);Le=mat(lev,.6);s.so=[Tige(nom+'s%d'%i,So,9,8,s.cr) for i in(0,1)];s.bo=Tige(nom+'b',Le,15,8,s.cr);s.go=Tache(nom+'go',mat('#3a0c12',.5),s.cr);s.la=Tache(nom+'la',mat('#d9626a',.4,coat=.4),s.cr);s.jo=[Tache(nom+'j%d'%i,mat(joue,.95,'grain',3,.3,.1,sheen=.3),s.cr) for i in(0,1)]
        for i,q in enumerate((-1,1)):s.jo[i].met(q*.70,-.32,.19,.15,1.006)
        s.lar=[[Tige(nom+'l%d%d'%(i,k),EAU(),7,10,s.cr) for k in(0,1,2)] for i in(0,1)]
        # membres
        s.bra=[Tige(nom+'br%d'%i,Ha,15,12,s.root) for i in(0,1)];s.ma=[vide(nom+'m%d'%i,s.root) for i in(0,1)]
        for i,q in enumerate((-1,1)):
            s.ma[i].rotation_mode='QUATERNION';B=Bati();k=bras[1]/.045
            if main=='mitaine':
                B.met(sculpte([D3(sph(.052*k,16,(1,.72,1.15)),(0,0,-.035*k)),tube([(-q*.02*k,-.01,-.02*k),(-q*.055*k,-.018*k,-.035*k),(-q*.066*k,-.02*k,-.058*k)],.021*k,8)]+[tube([(x*k,0,-.06*k),(x*1.1*k,-.008*k,-.10*k)],.019*k,8) for x in(-.028,0,.028)],.008*k,3),P,v=0)
            else:
                B.met(sph(.036*k,14,(1,.6,1.2)),P,(0,0,-.03*k),v=0)
                for x,l in((-.030,.12),(-.010,.15),(.012,.145),(.032,.11)):B.met(tube(courbe((x*k,0,-.05*k),(x*1.35*k,-.012*k,-(.05+l*.5)*k),(x*1.2*k,-.03*k,-(.05+l)*k),n=6),np.linspace(.0125,.006,13)*k,8),P,v=0,c=.95)
                B.met(tube(courbe((-q*.02*k,0,-.02*k),(-q*.06*k,-.012*k,-.06*k),(-q*.062*k,-.025*k,-.11*k),n=6),np.linspace(.013,.007,13)*k,8),P,v=0,c=.95)
            B.met(tube([(.050*k*math.cos(t),.046*k*math.sin(t),.012) for t in np.linspace(0,2*PI,21)],.016*k,8,False),Ha,v=0,c=.82);B.fin(nom+'_m%d'%i,s.ma[i])
        s.jam=[];s.pi=[]
        if not jupe:
            s.jam=[Tige(nom+'ja%d'%i,Ja,13,10,s.root) for i in(0,1)]
            for i in(0,1):
                p=vide(nom+'pi%d'%i,s.root);B=Bati();B.met(sculpte([D3(sph(.058,16,(.95,1.35,.66)),(0,-.030,.034)),D3(sph(.045,12,(1,1,.9)),(0,.015,.055))],.010,3),Pi,v=0);B.fin(nom+'_pi',p);s.pi.append(p)
        s.base={};s.mine()
    def mine(s,**k):
        """ouv paupieres 0..1.15 ; rx,ry regard ; so hauteur et sa pente des sourcils (>0 colere, <0 chagrin) ; sou courbure et go ouverture de la bouche ; lar larmes 0..1 ; t temps des larmes"""
        E=dict(ouv=.92,ouvd=None,bas=0,rx=0,ry=0,pup=1,so=0,sa=0,sou=.5,go=0,larg=1,lar=0,t=0,onde=0,langue=0);E.update(s.base);E.update(k);ce=s.oeil
        for i,(o,pu,pa) in enumerate(s.yeux):
            q=(-1,1)[i];r=ce*.60*E['pup'];x,z=E['rx']*ce*.42,E['ry']*ce*.42;y=-ce*.56*math.sqrt(max(.05,1-(x/ce)**2-(z/ce)**2))*.86;pu.location=(x,y,z);pu.scale=(r,r*.8,r);pu.rotation_euler=(z/ce*.7,0,x/ce*.7);w=E['ouv'] if i==0 or E['ouvd'] is None else E['ouvd'];pa[0].rotation_euler=(mix(.10,-1.50,min(1.15,w)),-q*.16*(E['sa']<0)*min(1,-E['sa']),0);pa[1].rotation_euler=(mix(-.06,1.45,min(1,w*1.3))*(1-E['bas']),0,0)
            c,e=q*.40,.10+ce*1.36+E['so']*.12;a=.27;P=[surf(np.array(c+q*a*u),np.array(e+.045*(1-u*u)+E['sa']*.13*u),1.035) for u in np.linspace(-1,1,7)];s.so[i].met(P,[.030,.052,.052,.026],True)
            for k in(0,1,2):
                L=s.lar[i][k]
                if E['lar']<=0 or (k==1 and E['lar']<.4):L.o.hide_render=True;continue
                L.o.hide_render=False;az=q*(.40+.10)+q*.05*k
                if k==2:P=[surf(np.array(az+q*.03*u),np.array(-.20-.55*E['lar']*u),1.004) for u in np.linspace(0,1,7)];L.met(P,.020,True)
                else:
                    v=(E['t']*.55+k*.5+i*.23)%1;e=mix(-.17,-.95,v**1.5);g=.060*(.6+.4*E['lar'])*min(1,5*v+.3);P=[surf(np.array(az+q*.03*u),np.array(e+.16*u),1.012+.02*(1-u)) for u in np.linspace(0,1,6)];L.met(P,[g*.9,g,g*.55,g*.12],True)
        w=.30*E['larg'];y0=-.50;P=[surf(np.array(w*u),np.array(y0+E['sou']*.14*(u*u-.5)+E['onde']*.03*math.sin(u*9)),1.012) for u in np.linspace(-1,1,13)];g=E['go'];s.bo.o.hide_render=g>.06;s.bo.met(P,[.018,.032,.034,.032,.018],True)
        s.go.o.hide_render=s.la.o.hide_render=g<=.06
        if g>.06:s.go.met(0,y0-.03,w*(.75+.25*(E['sou']>.2)),.07+.20*g,1.012,haut=max(0,min(.75,E['sou'])));s.la.met(0,y0-.03-.12*g,w*.5,.04+.07*g,1.018) if not E['langue'] else s.la.met(0,y0-.09-.10*E['langue'],.13,.15*E['langue'],1.05,.05)
    def pose(s,p=(0,0,0),rz=0,pen=0,cote=0,tors=0,tete=(0,0,0),haut=0,sq=1.):
        """tete : (leve, tourne, incline) ; haut : hauteur du bassin en plus ou en moins (assis : negatif)"""
        s.root.location=p;s.root.rotation_euler=(0,0,rz);s.corps.location=(0,0,s.h[0]+haut);s.corps.rotation_euler=(pen,cote,tors);s.corps.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq);s.te.location=(0,0,s.h[1]);s.te.scale=(math.sqrt(sq),math.sqrt(sq),1/sq);s.te.rotation_euler=(-tete[0]-pen*.55,tete[2]-cote*.5,tete[1]);w=s.larg[0]
        for i,q in enumerate((-1,1)):s.main(i,(q*(s.larg[1]+.045),-.02,s.h[0]+haut+s.h[1]*.36));s.pied(i,(q*s.larg[1]*.48,0,0))
    def loc(s,P):a=s.root.rotation_euler[2];d=np.array(P,float)-np.array(s.root.location);c,n=math.cos(a),math.sin(a);return(d[0]*c+d[1]*n,-d[0]*n+d[1]*c,d[2])
    def _co(s,p):return np.array(s.corps.location)+rot(*s.corps.rotation_euler)@(np.array(p,float)*np.array(s.corps.scale))
    def main(s,i,c,monde=False,pole=None,tourne=0):
        q=(-1,1)[i];c=np.array(s.loc(c) if monde else c,float);A=s._co((q*s.larg[0]*.80,0,s.h[1]*.84));L=s.br[0];d=c-A;l=np.linalg.norm(d);u=d/(l+1e-9)
        if l>L*.99:c=A+u*L*.99;l=L*.99
        w=np.array(pole or (q*.6,.55,-.45),float);w=w-u*np.dot(w,u);w/=np.linalg.norm(w)+1e-9;K=(A+c)/2+w*math.sqrt(max(0,(L/2)**2-(l/2)**2));r=s.br[1];s.bra[i].met([A,A*.55+K*.45+w*.012,K*.92+(A+c)*.04,K*.45+c*.55+w*.012,c],[r*1.25,r*1.12,r*1.0,r*.98]);f=Vector(c-K).normalized();s.ma[i].location=c;s.ma[i].rotation_quaternion=(-f).to_track_quat('Z','Y')@Euler((0,0,(PI if f.y>0.0 and abs(f.z)<.8 else 0)*0+tourne)).to_quaternion()
    def pied(s,i,c,rx=0):
        if s.jupe:return
        q=(-1,1)[i];A=s._co((q*s.larg[1]*.45,0,.04));c=np.array(c,float);B=c+[0,.012,.05];M=(A+B)/2+[0,-.6*max(0,s.h[0]*1.15-np.linalg.norm(A-B))-.004,0];s.jam[i].met([A,M,B],[.050,.046,.042]);s.pi[i].location=c;s.pi[i].rotation_euler=(rx,0,q*.12)
    def marche(s,ph,a=.10,bras=True):
        s.corps.location[2]+=.014*abs(math.cos(ph));s.corps.rotation_euler[1]+=.05*math.sin(ph)
        for i,q in enumerate((-1,1)):
            f=ph+(PI if i else 0);s.pied(i,(q*s.larg[1]*.48,-a*math.sin(f),max(0,math.cos(f))*.07),-.5*max(0,-math.sin(f)))
            if bras:s.main(i,(q*(s.larg[1]+.05),a*1.1*math.sin(f),s.h[0]+s.h[1]*.38))
# ---------- chevelures en laine (reperes de tete)
def meches(B,m,L,v=.10):
    for P,R in L:B.met(tube(P,R,10),m,v=v)
def coif_mina(B):
    m=laine('#3b2017',2.2,.6);R=random.Random(3);L=[]
    for q in(-1,1):                                                     # raie au milieu, deux macarons
        for k in range(17):
            e=k/16;a0=np.array([q*.02,-.62+1.45*e,0]);a0[2]=.96*math.sqrt(max(.02,1-min(.97,(a0[1]/1.0)**2)));f=np.array([q*1.00,.12+.16*e,.46-.10*abs(e-.4)]);c=[];n=9
            for j in range(n):u=j/(n-1);p=a0*(1-u)+f*u;p=p/np.linalg.norm(p*[1,1/.96,1/.95])*(1.05+.05*math.sin(PI*u));c.append(p)
            L.append((c,np.interp(np.linspace(0,1,n),[0,.2,1],[.075,.10,.07])))
        for k in range(3):                                              # frange de cote
            L.append((courbe((q*.03,-.60,.86),(q*(.30+.12*k),-.92+.05*k,.72),(q*(.62+.13*k),-.76+.13*k,.40-.05*k),n=6),np.interp(np.linspace(0,1,13),[0,.4,1],[.06,.095,.045])))
        t=np.linspace(0,5.2*PI,60);r=np.linspace(.36,.05,60);L.append((np.stack([q*(1.04+r*np.cos(t)),-.02-.16*(1-r/.36),.70+r*np.sin(t)],1),.105));L.append((np.stack([q*(1.04+r*np.cos(t+1)),.24+.10*(1-r/.36),.70+r*np.sin(t+1)],1),.105));B.met(sph(.36,16,(1,.62,1)),m,(q*1.04,.11,.70),v=0)
        B.met(tube([(q*.76+.22*math.cos(a)*.7,.10+.24*math.sin(a),.52-q*.22*math.cos(a)*.7) for a in np.linspace(0,2*PI,21)],.055,8,False),feutre('#f3c14b'),v=0)
    for k in range(16):a=mix(.10,PI-.10,k/15);L.append((courbe((.30*math.cos(a),.35,.92),(.92*math.cos(a),.35+.62*math.sin(a),.45),(.90*math.cos(a),.30+.72*math.sin(a),-.30),n=6),.10))
    B.met(sph(1.0,24,(1.0,.90,.97)),m,(0,.12,.10),v=0,c=.8);meches(B,m,L)
def coif_mamie(B):
    m=laine('#d9d2e6',2.5,.7);R=random.Random(5)
    for i in range(210):
        a=R.uniform(-.62,PI+.62);e=R.uniform(-.25,1.5);p=surf(np.array(a+PI/2),np.array(e),1.06)
        if p[1]<-.46 and p[2]<.50-.10*abs(p[0]):continue
        r=R.uniform(.12,.19);t=np.linspace(0,3.4*PI,18);u=np.linspace(1,.25,18);n=p/np.linalg.norm(p);x=np.cross(n,[0,0,1.]);x/=np.linalg.norm(x)+1e-6;y=np.cross(n,x);B.met(tube(p+np.outer(r*u*np.cos(t),x)+np.outer(r*u*np.sin(t),y)+np.outer(.16*np.linspace(0,1,18),n),.062,6),m,v=.10)
    B.met(sph(1.0,24,(1.0,.88,.97)),m,(0,.14,.08),v=0,c=.7)
    for q in(-1,1):B.met(sph(.075,12),mat('#fdf4e6',.12,coat=1,sss=.1),(q*1.06,-.02,-.27),v=0)
def longues(R,n,az,L,face=False,m0=.16):
    """meches mouillees jusqu'au sol"""
    o=[]
    for k in range(n):
        a=az(R);l=L*R.uniform(.80,1.0);x,y=math.sin(a),-math.cos(a);w=R.uniform(-.14,.14);P=courbe((x*.10,y*.10+.05,1.02),(x*.80,y*.78+.02,.72),(x*1.10,y*1.08,.0),(x*1.14+w*.5,y*1.12,-1.2),(x*1.20+w,y*1.10+.05,-l*.6),(x*1.25+w*1.6,y*1.12+.05,-l),n=7);o.append((P,np.interp(np.linspace(0,1,len(P)),[0,.25,.7,1],[m0*.6,m0,m0*.75,m0*.18])))
    return o
CH=lambda:mat('#7d8f93',.42,'bois',2.2,.5,.35,coat=.35,sheen=.2)
def coif_dame(B):
    R=random.Random(9);B.met(sph(1.0,24,(1.0,.88,.99)),CH(),(0,.13,.06),v=0,c=.7);meches(B,CH(),longues(R,46,lambda R:R.uniform(.95,2*PI-.95),7.6),.22)
def coif_pons(B):
    m=laine('#eceae2',2.5,.7)
    for q in(-1,1):
        for k in range(7):B.met(sph(.16,10),m,(q*(.92-.02*k),.0+.10*k,.18+.05*math.sin(k)),v=.05)
        B.met(tube(courbe((q*.02,-1.06,-.30),(q*.24,-1.06,-.32),(q*.46,-.92,-.20),n=6),np.linspace(.12,.03,13),8),m,v=0)
def coif_roux(B):
    m=laine('#c2452b',2.4,.6);L=[]
    for k in range(40):a=mix(.80,2*PI-.80,k/39);x,y=math.sin(a),-math.cos(a);L.append((courbe((x*.1,y*.1,1.02),(x*.95,y*.9,.55),(x*1.12,y*1.08,-.25),(x*1.02,y*.98,-.62),n=6),.115))
    for k in range(7):x=mix(-.55,.55,k/6);L.append((courbe((x*.3,-.35,.98),(x*.9,-.86,.76),(x*1.05,-.94,.50),n=6),.10))
    B.met(sph(1.0,24,(1.0,.90,.97)),m,(0,.12,.08),v=0,c=.8);meches(B,m,L);N=mat('#23232b',.4,coat=.3);B.met(tube([(1.18*math.cos(a),.05,1.18*math.sin(a)) for a in np.linspace(.0,PI,25)],.07,8),N,v=0)
    for q in(-1,1):B.met(cyl(.30,.30,.22,24,.05),feutre('#f3c14b'),(q*1.10-.11,.05,-.05),(0,PI/2,0),v=0)
def coif_sami(B):
    m=laine('#231a18',2.6,.6);R=random.Random(8);B.met(sph(1.0,24,(1.0,.90,.97)),m,(0,.12,.10),v=0,c=.8)
    for i in range(130):
        p=surf(np.array(R.uniform(.9,2*PI-.9)),np.array(R.uniform(-.1,1.5)),1.03) if i<95 else surf(np.array(R.uniform(-.8,.8)),np.array(R.uniform(.80,1.4)),1.03);B.met(sph(R.uniform(.12,.19),10),m,tuple(p),v=.15)
def tenue_mina(B,s):
    a,b=s.larg;H=s.h[1];m=feutre('#fff3da');P=[]
    for k in range(5):
        t=PI/2+k*2*PI/5
        P+=[(.052*math.cos(t),.052*math.sin(t)),(.024*math.cos(t+PI/5),.024*math.sin(t+PI/5))]
    for k in range(5):q=[P[2*k-1],P[2*k],P[2*k+1],(0,0)];B.met(prisme(q[::1],.012,.003),m,(0,-b*.80-.004,H*.42),(PI/2+.10,0,0),v=0)
    for z in(.13,.20):B.met(tube([(b*1.005*math.cos(t),b*.808*math.sin(t),H*z) for t in np.linspace(0,2*PI,41)],.008,6,False),m,v=0)
def tenue_mamie(B,s):
    a,b=s.larg;H=s.h[1];T=feutre('#4f7fae',.4);V,N,F=lathe([(b*1.03,.02),(b*1.05,.10),(b*1.0,H*.45),(a*1.03,H*.70)],36);k=[i for i,f in enumerate(F) if V[f][:,1].max()<-.02 and abs(V[f][:,0]).max()<b*.80];B.met((V*[1,.82,1],N,F[k]),T,v=0);B.met(tube([(b*1.0*math.cos(t),b*.83*math.sin(t),H*.47) for t in np.linspace(0,2*PI,41)],.013,8,False),T,v=0,c=.8);B.met(tissu(.15,.02,.10,.01,6,.002),T,(.0,-b*.90,H*.24),v=0,c=1.2)
    C=laine('#e9d8b4',3.2);R=random.Random(2)                          # chale au crochet
    for j,(z,r) in enumerate(((.97,.62),(.90,.86),(.82,1.02),(.73,1.10))):
        n=22
        for k in range(n):t=2*PI*(k+.5*(j%2))/n;B.met(tube([(a*r*math.cos(t)*1.04+.024*math.cos(w)*math.sin(t)*-1,a*r*math.sin(t)*.86+.024*math.cos(w)*math.cos(t),H*z+.024*math.sin(w)-.03*max(0,-math.sin(t))) for w in np.linspace(0,2*PI,9)],.0085,5,False),C,v=.05)
def tenue_dame(B,s):
    a,b=s.larg;H=s.h[1];m=mat('#a9bdb8',.75,'toile',3.,.4,.3,sheen=.4);R=random.Random(7)
    for k in range(90):t=2*PI*(k+R.random()*.6)/90;x,y=math.cos(t),math.sin(t)*.8;r=b*R.uniform(1.0,1.05);l=R.uniform(.45,.95);B.met(tube(courbe((x*b*.90,y*b*.90,H*l),(x*r,y*r,H*l*.5),(x*r*1.12,y*r*1.12,.02+R.uniform(0,.05)),n=6),np.interp(np.linspace(0,1,13),[0,.3,.8,1],[.002,.009,.015,.004]),6),m,v=.16)
def creer():
    M=Poupee('mina',(.21,.34,.225),(.125,.150),(.31,.040),'#c98d62','#e4553f','#f3c14b','#2f6f74',coif=coif_mina,plus=tenue_mina,sourc='#3b2017')
    Y=Poupee('mamie',(.15,.46,.215),(.185,.225),(.38,.046),'#dba57c','#8a5fa6','#e8dcc8','#c4506a',coif=coif_mamie,plus=tenue_mamie,sourc='#d9d2e6',iris='#4a3a66',oeil=.28,nez=.13);Y.base=dict(sou=.8,ouv=.80)
    D_=Poupee('dame',(.02,1.36,.200),(.150,.27),(.80,.034),'#b9cfc9',('#93a9a6',3.,.4),'#93a9a6','#93a9a6',coif=coif_dame,plus=tenue_dame,main='longue',jupe=True,joue='#8fb0b4',sourc='#5d6e72',iris='#16303a',oeil=.34,lev='#4e6a72',cerne=1,nez=.08);D_.base=dict(sou=-.6,sa=-.9,so=.2,lar=1,ouv=.95)
    B=Bati();R=random.Random(4);meches(B,CH(),longues(R,9,lambda R:R.uniform(-.80,-.02),5.2),.22);D_.rid=B.fin('rideau',D_.cr);B=Bati();meches(B,CH(),longues(R,7,lambda R:R.choice((-1,1))*R.uniform(.72,.95),6.8),.22);D_.cad=B.fin('cadre_ch',D_.cr)
    P=Poupee('pons',(.22,.46,.21),(.165,.20),(.40,.042),'#e6b48e','#3f6b4f','#6b5a4a','#8a4a2a',coif=coif_pons,sourc='#eceae2',iris='#3a5a6a',oeil=.25,nez=.17);P.base=dict(ouv=.75)
    Z=Poupee('sami',(.24,.44,.21),(.150,.180),(.40,.040),'#8a5a3a','#5ea0a8','#4a3a5a','#c9553a',coif=coif_sami,sourc='#1c1412',iris='#2a1a10')
    X=Poupee('roux',(.24,.46,.21),(.150,.185),(.40,.040),'#f0c3a0','#e08a2e','#3a4a6a','#23232b',coif=coif_roux,sourc='#8a2c18',iris='#3a6a3a')
    return dict(M=M,Y=Y,D=D_,P=P,X=X,Z=Z)
if __name__=='__main__':
    H=creer();b=Bati();b.box(20,20,.1,mat('#5b8f8a',.9,'enduit'),(0,0,-.05));b.box(20,.2,8,mat('#3f7472',.9,'enduit'),(0,2,4));b.fin('sol')
    for k,(x,kw) in dict(M=(-1.0,dict(so=.2)),Y=(-.42,dict()),D=(.35,dict(t=.7)),P=(1.05,dict(sou=.8)),X=(1.62,dict(ouv=1.1,pup=.6,go=.3,sou=0,so=.6))).items():H[k].pose((x,0,0),-.18*x);H[k].mine(**kw)
    H['M'].main(0,(-.33,-.05,.74));H['D'].main(1,(.18,-.30,1.15));H['D'].rid.hide_render=True;lumiere(dict(ciel=['#bcd0e8','#8fb4e8','#5b8fd8','#3a5a9a'],sol=((-.5,-.7,.7),'#ffe2b8',3.4,4),halo=('#fff',0,0),brume=('#fff',90,0,0),amb=.5,expo=.1));moteur(1500,1100,16,False)
    a=sys.argv[2] if len(sys.argv)>2 else 'tous'
    if a=='tous':cadre((.2,-6.2,1.25),(.25,0,.98),24,f=16)
    else:x={'M':-1.0,'Y':-.42,'D':.35,'P':1.05,'X':1.62}[a];h=H[a];z=sum(h.h);cadre((x-.12,-1.9,z+.1),(x,0,z-.08),26,f=16)
    S.render.filepath=sys.argv[1];bpy.ops.render.render(write_still=True)
