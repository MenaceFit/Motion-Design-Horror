"""Portrait carre pour photo de profil : Felix, son dragonneau et l'aiguille, devant le grand cadran.
python portrait.py sortie.png [cote] [echantillons] ; puis montage : python portrait_fin.py sortie.png final.png"""
from toon import *
import skia
from mathutils import Quaternion
R=random.Random(7);HX=.68
# ---------- outils
def base_n(n,haut=(0,0,1)):
    n=np.array(n,float);n/=np.linalg.norm(n)+1e-9;h=np.array(haut,float);x=np.cross(h,n);x/=np.linalg.norm(x)+1e-9;return np.stack([x,np.cross(n,x),n],1)
def sur(g,p,n,haut=(0,0,1)):V,N,F=g;M=base_n(n,haut);return V@M.T+np.array(p),N@M.T,F
def zone(p,c,coul,f,t):
    l=D.lights.new('z','AREA');l.color=lin(coul);l.energy=f;l.size=t;o=D.objects.new('z',l);COL.objects.link(o);o.location=p;o.rotation_euler=(Vector(c)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
def eclat(p,h,f,r):o=lampe(h,f,p,r);return o
def fibo(n,z0=-1,z1=1):
    i=np.arange(n)+.5;z=z0+(z1-z0)*i/n;a=i*PI*(3-5**.5);q=np.sqrt(1-z*z);return np.stack([q*np.cos(a),q*np.sin(a),z],1)
# ---------- visage peint (2048 px = 1,36 unite)
def visage_peint(chemin):
    N_=2048;sf=skia.Surface(N_,N_);cv=sf.getCanvas();cv.clear(skia.ColorTRANSPARENT);u=N_/(2*HX);X=lambda x:(x+HX)*u;Y=lambda z:(HX-z)*u
    c_=lambda h,a=1.:skia.Color(*[int(h[i:i+2],16) for i in(1,3,5)],int(255*a))
    def pl(h,a=1.,fl=0):q=skia.Paint(AntiAlias=True,Color=c_(h,a));fl and q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,fl));return q
    def tr(h,w,a=1.,fl=0):q=pl(h,a,fl);q.setStyle(skia.Paint.kStroke_Style);q.setStrokeWidth(w);q.setStrokeCap(skia.Paint.kRound_Cap);q.setStrokeJoin(skia.Paint.kRound_Join);return q
    def ch(P,ferme=True):
        p=skia.Path();p.moveTo(X(P[0][0]),Y(P[0][1]))
        for q in P[1:]:
            k=[f(v) for i in range(0,len(q),2) for f,v in((X,q[i]),(Y,q[i+1]))];(p.lineTo if len(k)==2 else p.quadTo if len(k)==4 else p.cubicTo)(*k)
        if ferme:p.close()
        return p
    K_='#190b0c'
    for s,cx,leve in((-1,-.275,-.018),(1,.275,.012)):
        i,e=cx-s*.180,cx+s*.205;hz=.015;ti=hz+.050+leve;te=hz+.128+leve                                  # i : coin du nez, e : tempe
        haut=[(i,hz-.012),(i+s*.05,ti+.030,cx+s*.10,te+.030,e,hz+.052)];tout=[*haut,(e-s*.012,hz-.075,cx+s*.02,hz-.122,cx-s*.04,hz-.112),(i+s*.05,hz-.098,i+s*.012,hz-.05,i,hz-.012)]
        A=ch(tout);cv.drawPath(A,tr('#7a2f1e',50,.40,26));cv.drawPath(A,pl('#fbf6f2'));cv.save();cv.clipPath(A,True)
        px,py,r=X(cx+.022),Y(hz+.004+leve*.6),.094*u
        cv.drawCircle(px,py,r*1.05,pl('#2a0f08'));cv.drawCircle(px,py,r*.95,pl('#a8480e'));cv.drawCircle(px,py+r*.42,r*.66,pl('#ffb13a',.85,r*.20));g=random.Random(3)
        for k in range(90):a=k*2*PI/90+g.uniform(-.03,.03);z=g.uniform(.62,.93);cv.drawLine(px+math.cos(a)*r*.44,py+math.sin(a)*r*.44,px+math.cos(a)*r*z,py+math.sin(a)*r*z,tr('#ffe09a' if k%2 else '#4a1604',r*.022,g.uniform(.25,.6)))
        cv.drawCircle(px,py,r*.47,pl('#0a0405'));cv.drawCircle(px,py-r*.8,r*.75,pl('#1a0606',.45,r*.22))
        q=ch(haut,False);cv.drawPath(q,tr('#38203a',92,.55,26));cv.restore()
        cv.save();cv.clipPath(A,True);cv.drawOval(skia.Rect.MakeXYWH(px-r*.62,py-r*.50,r*.46,r*.44),pl('#ffffff'));cv.drawCircle(px+r*.42,py+r*.38,r*.12,pl('#8ff4ff',.95));cv.drawCircle(X(i+s*.012),Y(hz-.018),15,pl('#e38a78'));cv.restore()
        cv.drawPath(ch([(e-s*.006,hz+.046),(e-s*.012,hz-.075,cx+s*.02,hz-.122,cx-s*.04,hz-.112),(i+s*.05,hz-.098,i+s*.012,hz-.05,i,hz-.012)],False),tr(K_,11,.85))
        cv.drawPath(ch([(i-s*.012,hz-.020),(i+s*.05,ti+.034,cx+s*.10,te+.040,e+s*.036,hz+.080),(e-s*.01,hz+.040,e-s*.02,hz+.052),(cx+s*.10,te+.006,i+s*.05,ti+.012,i-s*.012,hz-.020)]),pl(K_));cv.drawPath(ch([(i-s*.006,hz-.014),(i+s*.05,ti+.032,cx+s*.10,te+.034,e+s*.01,hz+.062)],False),tr(K_,22))
        cv.drawPath(ch([(i+s*.03,ti+.030),(cx+s*.04,te+.055,e-s*.02,hz+.110)],False),tr('#7a2a18',9,.55,2));cv.drawPath(ch([(i+s*.05,hz-.150),(cx,hz-.178,cx+s*.11,hz-.150)],False),tr('#8a3a24',9,.35,4))
    M_=ch([(-.150,-.322),(-.02,-.350,.12,-.335,.262,-.205),(.268,-.33,.16,-.452,.03,-.440),(-.07,-.432,-.12,-.375,-.150,-.322)])     # sourire en coin
    cv.drawPath(M_,tr('#8a3420',40,.40,20));cv.drawPath(M_,pl('#3a0a12'));cv.save();cv.clipPath(M_,True);cv.drawPath(ch([(-.16,-.31),(-.02,-.345,.12,-.330,.275,-.19),(.275,-.31,.15,-.415,.02,-.408),(-.07,-.402,-.13,-.37,-.16,-.31)]),pl('#fffaf2'))
    for x,z in((-.055,-.345),(.022,-.34),(.100,-.325),(.170,-.29),(.222,-.25)):cv.drawPath(ch([(x,z+.03),(x+.006,z-.04,x-.004,z-.085)],False),tr('#c9a99c',5,.75))
    cv.drawPath(ch([(-.15,-.322),(-.02,-.350,.12,-.335,.262,-.205)],False),tr('#5a2030',34,.45,12));cv.restore();cv.drawPath(M_,tr(K_,15))
    cv.drawPath(ch([(.250,-.170),(.292,-.190,.290,-.250)],False),tr('#6a2214',15,.8,2));cv.drawPath(ch([(-.165,-.300),(-.176,-.322,-.166,-.345)],False),tr('#6a2214',11,.6,2));cv.drawPath(ch([(.0,-.50),(.05,-.514,.10,-.498)],False),tr('#8a3420',13,.40,6))
    for s in(-1,1):cv.drawCircle(X(s*.012),Y(-.13),20,pl('#a8482c',.0))
    sf.makeImageSnapshot().save(chemin,skia.kPNG)
def peinture(img,r=.25):
    m=decal(img,r);p=m.node_tree.nodes[next(q.name for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED')];p.inputs['Coat Weight'].default_value=.6;p.inputs['Coat Roughness'].default_value=.08;return m
# ---------- cheveux
def boucle(b,m,p0,p1,p2,r,brins=6,tw=1.6):
    """une meche : ame + brins torsades qui convergent vers la pointe"""
    P=courbe(p0,p1,p2,n=9);n=len(P);u=np.linspace(0,1,n);w=np.interp(u,[0,.30,.75,1],[.75,1,.62,.05])*r;T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];a=np.cross(T,[.3,.2,1.]);a/=np.linalg.norm(a,axis=1)[:,None];c=np.cross(T,a);b.met(tube(P,w*.80,9),m,v=0,c=.70);t0=R.uniform(0,6)
    brins+=4;[b.met(tube(P+(a*np.cos(f)[:,None]+c*np.sin(f)[:,None])*(w*.68)[:,None]*(1+.06*(k%2)),w*(.37+.05*(k%3==0)),8),m,v=.20) for k in range(brins) for f in(t0+k*2*PI/brins+tw*u,)]
def tignasse(b,m):
    b.met(sculpte([D3(boite(1.40,1.16,.62,.24,4),(0,.10,.50)),D3(sph(.60,20,(1.05,.85,.55)),(.05,.02,.80))],.035,3),m,v=0,c=.55)
    G=random.Random(21)                                                                          # grandes meches, chacune avec sa taille et son caprice
    for j,(y,nb) in enumerate(((.46,6),(.26,7),(.06,6),(-.14,7),(-.32,6),(-.46,7))):
        for k in range(nb):
            x=max(-.62,min(.62,-.60+1.20*(k+(.5 if j%2 else .15))/(nb-.4)+G.uniform(-.05,.05)));g=1-.42*abs(x+.05);H=(.62-.05*abs(j-3))*g*G.uniform(.72,1.22);d=.16+.30*(x+.62)/1.24+G.uniform(-.09,.12);av=(-.02,-.04,-.06,-.12,-.20,-.30)[j]
            boucle(b,m,(x,y,.58),(x+d*.15+G.uniform(-.04,.04),y+av,.72+H*.62),(x+d*1.25,y+av*.5+G.uniform(-.10,.10),.70+H),G.uniform(.105,.155),6,G.uniform(.8,2.2))
    for x0,z0,x1,y1,z1,x2,y2,z2,q in((-.56,.66,-.76,-.80,.66,-.74,-.70,.30,.105),(-.40,.70,-.52,-.86,.74,-.60,-.74,.42,.110),(-.24,.72,-.30,-.90,.80,-.44,-.76,.33,.120),(-.06,.72,-.04,-.88,.82,-.20,-.77,.50,.100),(.10,.72,.12,-.92,.82,-.07,-.78,.37,.125),(.26,.72,.34,-.88,.84,.20,-.76,.52,.095),(.40,.72,.52,-.90,.82,.36,-.77,.44,.115),(.56,.68,.72,-.82,.72,.66,-.72,.36,.110),(-.10,.74,.10,-.86,1.00,.40,-.84,1.02,.13),(.22,.74,.42,-.84,1.00,.76,-.78,.94,.13),(-.42,.74,-.34,-.84,1.02,-.06,-.86,1.12,.13)):boucle(b,m,(x0,-.46,z0),(x1,y1,z1),(x2,y2,z2),q,6,G.uniform(.6,1.8))   # frange
    for q in(-1,1):
        for j in range(3):
            for k in range(6):y=-.50+.20*k+G.uniform(-.04,.04);z=.72-.19*j;boucle(b,m,(q*.60,y,z),(q*(.90-.03*j),y+G.uniform(-.03,.05),z-.08),(q*(.80+G.uniform(-.02,.07)),y+.12+G.uniform(-.10,.08),z-.38+G.uniform(-.10,.08)+(.14 if j==2 and 2<=k<=4 else 0)),G.uniform(.085,.125),6,G.uniform(.6,1.8))
    for j in range(3):
        for k in range(8):x=-.6+k*.17;z=.72-.3*j;boucle(b,m,(x,.55,z),(x*1.05,.84,z-.12),(x*1.04,.72,z-.46),.12,5)
def sourcil(b,m,s,leve):
    """poils orientes le long d'un arc epais"""
    A=np.array([s*.095,-.622,.165+leve*.25]);B=np.array([s*.26,-.655,.262+leve]);C=np.array([s*.495,-.622,.215+leve]);b.met(tube(courbe(A,B,C,n=8),np.interp(np.linspace(0,1,17),[0,.15,.6,1],[.030,.042,.034,.010]),10),m,v=0,c=.6)
    for i in range(120):
        u=R.random()**.9*.95;P=(1-u)**2*A+2*u*(1-u)*B*1.0+u*u*C;P=P+(.5*(1-abs(2*u-1)))*np.array([0,-.012,.012]);T=2*(1-u)*(B-A)+2*u*(C-B);T/=np.linalg.norm(T);e=np.interp(u,[0,.15,.6,1],[.034,.046,.036,.008]);o=R.uniform(-1,1);P=P+np.array([0,-.030*math.sqrt(1-o*o)-.006,o*e]);d=T*.105+np.array([0,-.006,.045*(1-u)+.012*o]);b.met(tube([P,P+d*.5+[0,-.008,0],P+d],[.0095,.0085,.002],5),m,v=.25)
# ---------- lumiere qui court : cadran incomplet autour de l'oeil, puis coutures
def neon(b,P,r=.0105,m=None):b.met(tube(P,r,8),m or NEO,v=0)
def marques(b):
    """un quart de cadran allume autour de la pommette, qui file vers l'oreille et le cou"""
    y=-.612;c=np.array([.275,.030]);pt=lambda a,r:(c[0]+r*math.sin(a),y,c[1]+r*math.cos(a));g=math.radians
    neon(b,[pt(a,.262) for a in np.linspace(g(92),g(166),30)],.0100)
    for i in range(7):a=g(93+i*12);k=i%3==0;neon(b,[pt(a,.288),pt(a,.352 if k else .318)],.0105 if k else .0062)
    neon(b,[(.355,y,-.35),(.355,y,-.43),(.430,y,-.505),(.430,y+.004,-.60),(.430,y+.06,-.665)],.0095);b.met(sph(.021,14),NEO,(.355,y,-.35),v=0)
    x=.684;neon(b,[(.565,y+.012,-.09),(.645,-.55,-.09),(x,-.44,-.09),(x,-.34,-.09),(x,-.24,-.19),(x,-.24,-.40),(x,-.32,-.48),(x-.004,-.32,-.60)],.0095)
    neon(b,[(x,-.36,-.21),(x,-.36,-.34),(x,-.44,-.42),(x,-.44,-.50)],.0075);b.met(sph(.021,14),NEO,(x,-.36,-.21),v=0)
    neon(b,[(.30,y,.44),(.30,y,.345),(.335,y,.31)],.0085)
def dragonneau(b,E,E2,Ve,Co,Di,Pu):
    """une boule d'ecailles de mauvaise humeur, assise ; hauteur 1,5, face -Y"""
    ec=lambda C,r,n,k,z0=-1,z1=1,m=E,f=None:[b.met(sur(sph(k,10,(1,1.25,.34)),np.array(C)+q*np.array(r),q/np.array(r),(0,0,1)),m,v=.16) for q in fibo(n,z0,z1) if f is None or f(q)]
    b.met(sph(1,28,(.43,.40,.56)),E,(0,.02,.44),v=0,c=.7);ec((0,.02,.44),(.43,.40,.56),250,.068,-.8,.9,f=lambda q:not(q[1]<-.52 and abs(q[0])<.52))
    for k in range(7):z=.06+k*.115;w=.27*math.sqrt(max(.1,1-((z-.44)/.62)**2));y=.02-.40*math.sqrt(max(0,1-((z-.44)/.57)**2));b.met(sph(1,18,(w,.085,.074)),Ve,(0,y+.012,z),(-.10,0,0),v=.05)
    H=np.array([0,-.10,1.12]);b.met(sculpte([D3(sph(1,24,(.46,.40,.36)),(0,0,0)),D3(sph(1,20,(.30,.27,.18)),(0,-.33,-.11)),D3(sph(1,14,(.10,.10,.10)),(-.15,-.50,-.02)),D3(sph(1,14,(.10,.10,.10)),(.15,-.50,-.02)),*[D3(sph(1,14,(.17,.16,.15)),(q*.31,-.12,-.14)) for q in(-1,1)]],.022,4),E,H,v=0)
    ec(H,(.465,.405,.365),190,.060,-.1,1,f=lambda q:q[1]>-.45 or q[2]>.80)
    for q in(-1,1):
        o=H+[q*.205,-.300,.075];b.met(sph(.158,24),Di,o,v=0);d=np.array([.16,-1,-.02]);d/=np.linalg.norm(d);b.met(sur(sph(1,20,(.082,.082,.018)),o+d*.150,d),mat('#ffb01e',.2,coat=1,emit=.55),v=0);b.met(sur(sph(1,16,(.030,.062,.014)),o+d*.166,d),Pu,v=0);b.met(sph(.017,10),lum('#ffffff',3),o+d*.172+[-.032,0,.036],v=0)
        V,N,F=sph(.176,28);F=np.array([f for f in F if V[f][:,2].min()>-.004]);b.met((V,N,F),E,o,(-.30,-q*.26,0),v=0,c=.86);b.met(tube([(q*.04,-.500,.150),(q*.20,-.490,.245),(q*.40,-.34,.330),(q*.50,-.20,.45)]+H,[.040,.058,.046,.008],10),E2,v=0)
        b.met(tube(courbe(H+[q*.24,.05,.28],H+[q*.36,.14,.52],H+[q*.27,.10,.74],n=8),np.linspace(.085,.010,17),12),Co,v=0);[b.met(tube([(H+[q*(.24+.115*math.sin(PI*u*.8)),.05+.08*u,.28+.40*u])+.075*(1-u*.7)*np.array([math.cos(a),math.sin(a),0]) for a in np.linspace(0,2*PI,13)],.010,5,False),Co,v=0,c=.7) for u in(.12,.28,.44,.60)]
        b.met(sph(.026,10,(1,.6,1)),Pu,H+[q*.15,-.592,.0],v=0);b.met(tube(courbe(H+[q*.42,.0,.06],H+[q*.62,.10,.12],H+[q*.74,.16,.30],n=6),np.linspace(.07,.008,13),9),E2,v=0)
        b.met(sculpte([D3(sph(1,14,(.15,.22,.09)),(q*.22,-.32,-.06))]+[tube(courbe((q*.22+k*.085,-.42,-.05),(q*.22+k*.10,-.54,-.03),(q*.22+k*.10,-.58,-.13),n=4),.050,8) for k in(-1,0,1)],.022,3),E,v=0);[b.met(tube([(q*.22+k*.10,-.575,-.11),(q*.22+k*.10,-.60,-.17),(q*.22+k*.10,-.585,-.24)],[.036,.026,.004],8),Di,v=0) for k in(-1,0,1)]
        b.met(tube(courbe((q*.36,-.10,.62),(q*.48,-.30,.48),(q*.20,-.46,.46),n=6),np.linspace(.10,.062,13),10),E,v=0)
        W_=[(q*.34,.22,.72),(q*.86,.36,1.32),(q*1.06,.40,.98),(q*1.02,.38,.62),(q*.72,.32,.36),(q*.40,.24,.34)]
        [b.met(tube([W_[0],W_[k]],[.042,.014],8),E2,v=0) for k in range(1,6)];b.met(sph(.03,8),Di,W_[1],v=0);P=np.array(W_);F_=[(0,i,i+1) for i in range(1,5)];n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);b.met((P,np.tile(n,(6,1)),F_),VOI,v=0)
    b.met(tube(courbe(H+[-.25,-.40,-.215],H+[-.10,-.565,-.165],H+[.10,-.565,-.165],H+[.25,-.40,-.215],n=6),.012,6),Pu,v=0);b.met(tube([H+[.15,-.555,-.17],H+[.155,-.575,-.11]],[.024,.004],8),Di,v=0)
    for k in range(6):u=k/5;b.met(tube([(0,.0+.30*u,1.46-.10*u-.55*u*u),(0,.10+.36*u,1.62-.12*u-.6*u*u)],[.075,.006],8),E2,v=0)
    T=courbe((.05,.25,.10),(-.30,.10,-.02),(-.52,-.35,-.10),(-.46,-.52,-.50),(-.60,-.50,-.92),(-.46,-.52,-1.20),n=10);r=np.linspace(.17,.035,len(T));b.met(tube(T,r,14),E,v=0,c=.8);[b.met(sur(sph(r[i]*.55,10,(1,1.2,.4)),T[i]+q*r[i],q),E,v=.16) for i in range(6,len(T)-2) for q in(np.array([math.cos(a),-abs(math.sin(a)),.0]) for a in np.linspace(.15,PI-.15,5)+(i%2)*.3)]
    b.met(D3(boite(.17,.05,.17,.02,2),(0,0,0),(0,PI/4,0)),E2,T[-1]+[0,0,-.06],v=0)
def echarpe(b,m,rx,ry,z,r,g,pen=0):
    """tour d'etoffe souple : plis longs, pas de maille"""
    n,k=200,34;t=np.linspace(0,2*PI,n,endpoint=False);a=np.arange(k)*2*PI/k;T,A=np.meshgrid(t,a,indexing='ij');q=np.random.default_rng(g).uniform(0,6,6)
    pli=.055*np.sin(3*A+1.6*np.sin(T+q[0])+q[1])+.040*np.sin(5*A+2.2*np.sin(2*T+q[2])+q[3])+.022*np.sin(9*A+3*np.sin(T*2+q[4])+q[5]);R_=r*(1+pli*2.0);X_=rx+R_*np.cos(A)*.86;Y_=ry+R_*np.cos(A)*.86
    V=np.stack([X_*np.cos(T),Y_*np.sin(T),z+pen*np.sin(T+.4)+.03*np.sin(2*T+q[0])+R_*np.sin(A)*1.12],2).reshape(-1,3);i,j=np.meshgrid(np.arange(n),np.arange(k),indexing='ij');i,j=i.ravel(),j.ravel();F=np.stack([i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k],1);b.met((V,lisse(V,F),F),m,v=0)
def pique(b,P,m,pas=.075,l=.045,r=.0085):
    """surpiqures"""
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];f=lambda s:np.array([np.interp(s,d,P[:,i]) for i in range(3)]);[b.met(tube([f(s),f(s+l)],r,6),m,v=0) for s in np.arange(0,d[-1]-l,pas)]
if __name__=='__main__':
    SOR=sys.argv[1];N_=int(sys.argv[2]) if len(sys.argv)>2 else 1000;SP=int(sys.argv[3]) if len(sys.argv)>3 else 40
    NEO=lum('#00a4ff',2.3,True);PE=mat('#dc8c58',.42,'grain',2.2,.05,.05,sss=.22,coat=.12);CH=mat('#d23a0c',.30,None,coat=.35,spec=.6);SO=mat('#5a1a0a',.5);T1=mat('#143f9e',.72,'toile',1.7,.55,.22,sheen=.35);T2=mat('#0a1f58',.75,'toile',1.7,.55,.22,sheen=.3);OR=mat('#e2a53a',.24,met=1);EC=mat('#f0a018',.80,'toile',2.6,.6,.25,sheen=.5);CU=mat('#5a2f1a',.5,'grain',2.5,.35,.3,coat=.15);FI=mat('#f2d9a8',.7)
    VOI=mat('#ff7a2a',.5,sss=.3);E=mat('#c8281e',.36,None,coat=.45);E2=mat('#ffb638',.34,coat=.4);Ve=mat('#ffc870',.42,coat=.3);Co=mat('#3a1a20',.35,coat=.5);Di=mat('#fff4dc',.18,coat=1);Pu=mat('#0a0406',.15,coat=1)
    # la tete
    b=Bati();TET=((0,0,0),(.05,.075,-.30))
    with b.pousse(*TET):
        b.met(boite(2*HX,1.22,2*HX,.20,8),PE,v=0);[b.met(sculpte([D3(sph(1,18,(.09,.15,.20)),(q*.72,.06,-.03))],.018,2),PE,v=0) for q in(-1,1)];[b.met(tube(courbe((q*.79,-.04,.06),(q*.80,.04,.12),(q*.80,.13,.02),n=6),.018,7),PE,v=0,c=.72) for q in(-1,1)]
        tignasse(b,CH);sourcil(b,SO,-1,-.045);sourcil(b,SO,1,.040);marques(b)
    b.met(cyl(.36,.40,.5,32,.02),PE,(0,.06,-1.08),v=0);o=b.fin('tete')
    p=f'{TMP}/portrait_visage.png';visage_peint(p);f=plan('face',2*HX,2*HX,peinture(p));M=Matrix.Translation((0,0,0))@Euler(TET[1]).to_matrix().to_4x4()@Matrix.Translation((0,-.6125,0))@Euler((PI/2,0,0)).to_matrix().to_4x4();f.matrix_world=M
    # le blouson
    b=Bati()
    with b.pousse((0,.08,0),(0,0,-.10)):
        b.met(tissu(2.25,1.16,2.0,.34,40,.020,1.4,3,[(.2,.012,.5)]),T1,(0,0,-1.98),v=0)
        for q in(-1,1):
            with b.pousse((q*1.16,-.02,-1.56),(0,q*-.30,0)):b.met(tissu(.80,.92,1.5,.36,30,.028,1.7,5+q,[(.3,.022,.25)]),T1,(0,0,-.18),v=0,c=.95)
            P=[(q*.98,-.50+.0*k,-1.02-.12*k) for k in range(9)];b.met(tube([(q*(.80+.02*k),-.585-.012*math.sin(k*.6),-1.03-.12*k) for k in range(10)],.020,8),OR,v=0);pique(b,[(q*(.86+.02*k),-.590,-1.05-.12*k) for k in range(9)],FI)
        b.met(boite(.62,.10,1.9,.04,3),T2,(0,-.575,-1.95),v=0);[b.met(tube([(q*.315,-.632,-1.0),(q*.315,-.632,-2.8)],.018,8),OR,v=0) for q in(-1,1)];[pique(b,[(q*.255,-.632,-1.1),(q*.255,-.632,-2.7)],FI) for q in(-1,1)]
        [b.met(sph(.055,18,(1,.5,1)),OR,(q*.16,-.645,z),v=0) for q in(-1,1) for z in(-1.42,-1.72,-2.02)]
        with b.pousse((.56,-.70,-1.50),(.10,0,-.05)):montre_geo(b,.27,None,1.1)
        b.met(tube(courbe((.56,-.70,-1.20),(.60,-.70,-1.10),(.62,-.62,-1.0),n=5),.016,7),OR,v=0)
        echarpe(b,EC,.58,.54,-.86,.170,3,.05);echarpe(b,EC,.66,.62,-1.06,.190,8,-.06)
    # coutures de lumiere sur le blouson et le cou
        y=-.60
        for q,P in((1,[(.40,-.66,-1.30),(.40,-.66,-1.86),(.52,-.655,-1.98),(.72,-.64,-1.98)]),(-1,[(-.42,-.66,-1.75),(-.42,-.66,-2.02),(-.60,-.64,-2.14)])):neon(b,P,.0125);b.met(sph(.026,12),NEO,P[-1],v=0)
    b.fin('corps')
    # le poing et l'aiguille
    b=Bati();O=np.array([1.13,-.80,-1.20]);d=np.array([-.03,.20,1.]);d/=np.linalg.norm(d)
    with b.pousse(tuple(O-d*.42),tuple(Vector(d).to_track_quat('Z','Y').to_euler()),1.22):aiguille_geo(b,2.35,.115);[neon(b,[(0,q*.046,.60),(0,q*.040,1.40)],.0085) for q in(-1,1)];[neon(b,[(0,q*.034,1.86),(0,q*.012,2.18)],.006) for q in(-1,1)]
    with b.pousse(tuple(O),(.06,-.02,-.22)):
        b.met(boite(.52,.40,.56,.13,6),PE,(.02,.06,0),v=0)
        for k in range(4):z=.205-.137*k;l=(.45,.49,.47,.40)[k];b.met(boite(l,.27,.128,.058,6),PE,(.0,-.205,z),v=0);b.met(boite(.20,.30,.124,.056,6),PE,(.215-.01*k,-.10,z),(0,0,-.5),v=0)
        b.met(boite(.40,.17,.155,.072,6),PE,(-.02,-.365,.14),(0,.42,.05),v=0);b.met(boite(.17,.24,.17,.075,6),PE,(-.21,-.25,.22),(0,.2,.3),v=0)
        for k in(1,2,3):z=.205-.137*k;neon(b,[(-.10,-.343,z),(.08,-.343,z)],.0085)
    b.met(tube(courbe(tuple(O+[.12,.12,-.12]),(1.33,-.55,-1.62),(1.30,-.25,-2.2),n=8),np.linspace(.31,.42,17),20),T1,v=0);c=O+[.13,.02,-.24];b.met(sculpte([D3(cyl(.35,.36,.20,30,.05),(0,0,0))],.024,2),T2,tuple(c-[0,0,.10]),(.30,.45,0),v=0)
    b.fin('arme')
    # le dragonneau
    b=Bati()
    with b.pousse((-1.04,-.24,-1.02),(0,-.03,.22),.66):dragonneau(b,E,E2,Ve,Co,Di,Pu)
    b.fin('dragon')
    # le grand cadran
    b=Bati();Fe=lum('#ffa836',1.7,True);Pi=mat('#24405a',.85,'enduit',.5,.6,.4)
    with b.pousse((.05,7.2,-.10),(PI/2,0,0),1.06):
        b.met(cyl(2.62,2.62,.05,120,.01),lum('#0b5f78',.55,True),v=0);b.met(cyl(1.55,1.55,.06,90,.01),lum('#1f9fb4',.85,True),v=0)
        for r,w in((2.66,.13),(2.12,.030),(1.62,.045),(1.05,.028)):b.met(tube([(r*math.cos(a),r*math.sin(a),.12) for a in np.linspace(0,2*PI,121)],w,10,False),OR if r>2.6 else Fe,v=0)
        for i in range(60):a=i*PI/30;b.met(boite(.07 if i%5==0 else .024,.20 if i%5==0 else .11,.05,.004,1),Fe,(2.36*math.sin(a),2.36*math.cos(a),.12),(0,0,-a),v=0)
        for i in range(12):
            a=i*PI/6;V,N,F=texte(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')[i],  .56,.06);q=rot(-PI/2);b.met((V@q.T,N@q.T,F),Fe,(1.87*math.sin(a),1.87*math.cos(a),.12),(0,0,-a),v=0);b.met(tube([(1.05*math.sin(a),1.05*math.cos(a),.1),(1.62*math.sin(a),1.62*math.cos(a),.1)],.022,6),Fe,v=0)
    b.box(14,.6,14,Pi,(0,7.75,0));[b.box(.55,.9,14,Pi,(q*x,7.3,0),v=.1) for q in(-1,1) for x in(3.25,4.3)];b.fin('fond')
    lumiere(dict(ciel=['#16384a','#1c5468','#0e2c44','#071626'],sol=((0,-1,.3),'#ffffff',0,5),halo=('#fff',0,0),brume=('#123',90,0,0),amb=.38,expo=.15))
    zone((-3.6,-5.2,3.6),(0,0,-.1),'#ffe2c4',470,1.6);zone((3.8,-4.0,-.6),(0,0,-.3),'#5ac8ff',120,2.5);zone((3.4,2.6,2.6),(0,0,.1),'#28c8ff',900,1.4);zone((-3.2,3.0,2.8),(-.3,0,.1),'#ff7a1a',900,1.4);zone((0,4.6,-4.5),(0,7.2,1),'#1c90b8',420,4);zone((-4.5,4.0,3.5),(-4,7.3,0),'#1c88b0',230,3);zone((4.5,4.0,3.5),(4,7.3,0),'#1c88b0',230,3);zone((3.0,-4.5,1.5),(1.3,-.6,.3),'#bfe8ff',90,1.0)
    moteur(N_,N_,SP,False);S.cycles.max_bounces=6;S.cycles.use_light_tree=True;CAM.data.sensor_fit='VERTICAL';CAM.data.sensor_height=36
    for m in(NEO,):m.cycles.emission_sampling='AUTO'
    cadre((.03,-8.6,.16),(.03,0,-.06),22.9,0,net=8.05,f=1.05,t=0,tremble=0);S.render.filepath=SOR;bpy.ops.render.render(write_still=True)
