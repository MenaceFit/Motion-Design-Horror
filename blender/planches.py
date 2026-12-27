"""Planches de design (images fixes). python planches.py <livreur|horlogere|duo|…> sortie.png [w h spp]"""
import sys
from costumes import *
from base import _tuile
from decor import paves,lanterne
DOUX=dict(ciel=['#f3dcc0','#c9d6e2','#86aed2','#4f82b8'],sol=((-.62,-.70,.62),'#ffd49c',5.2,1.0),halo=('#ffe9cc',.15,.2),brume=('#d9d6d6',40,.2,.3),amb=.42,expo=.0)
VL=dict(fin=1,iris='#6b4327',sourc='#3a241e',taches=1,pup=.82,joue=.42);VH=dict(fin=1,iris='#4f8f8a',sourc='#a9a7b0',cil=1,pup=.80,joue=.34,paup='#8a5040')
def mur(b,y=1.6,w=9,h=7,c='#4c7884',c2='#a8b88e',us=.55):
    M=[motif(bois_peint,c,c2,'#8c7a66',u_,e=.42,b=.8,dist=.05,r=.72,sale=.28) for u_ in(us,us*.72)];R=random.Random(3);x=-w/2
    while x<w/2:l=R.uniform(.30,.44);d=R.uniform(-.018,.018);b.met(boite(l-.014,.09,h,.016,2),M[R.random()<.4],(x+l/2,y+d,h/2-.1),(0,R.uniform(-.003,.003),0),v=.16);[b.met(sph(.020,8,(1,.5,1)),mat('#3b2a22',.5,met=.7),(x+l/2+q*l*.3,y+d-.047,z),v=.2) for z in(.35,2.1,3.9) for q in(-1,1)];x+=l
    b.met(boite(w,.04,h,.01,1),mat('#1a1512',.95),(0,y+.10,h/2),v=0);b.met(boite(w,.12,.26,.02,2),M[0],(0,y-.06,.12),v=0,c=.8)
def ombres(d,k=1):
    """feuillage et echelle hors champ, qui decoupent la lumiere"""
    b=Bati();R=random.Random(12);d=np.array(d,float);d/=np.linalg.norm(d);u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u);w=np.cross(u,d);m=mat('#304020',.9)
    for i in range(230):p=d*R.uniform(5.5,7)+u*R.gauss(1.9,.75)*k+w*R.gauss(2.5,.7)+np.array([0,1.2,.6]);b.met(D3(sph(1,8,(.17,.09,.012)),(0,0,0)),m,p,(R.uniform(-1,1),R.uniform(-1,1),R.uniform(0,6)),v=.2)
    for q in(-.24,.24):b.met(tube([d*6+u*(-1.45+q)+w*z+np.array([0,1.2,.6]) for z in(-2,5)],.035,6),m,v=0)
    for z in np.arange(-1.8,5,.42):b.met(tube([d*6+u*(-1.45+q)+w*z+np.array([0,1.2,.6]) for q in(-.24,.24)],.03,6),m,v=0)
    o=b.fin('gobo');o.visible_camera=False;return o
def herbe(b,P,n,g=1,h=.20):
    """touffes : brins courbes le long d'une ligne"""
    R=random.Random(g);M=[mat(c,.6,None,var=.1) for c in('#6d8a3a','#87a04a','#a8a55a','#4f6f33')];P=chemin(P,.05)[0]
    for i in range(n):
        c=np.array(P[int(R.triangular(0,len(P)-1))] if i%3 else R.choice(P))+[R.gauss(0,.05),R.gauss(0,.05),0];a=R.uniform(0,2*PI);l=h*R.uniform(.5,1.5);d=np.array([math.cos(a),math.sin(a),0])*l*R.uniform(.2,.7);b.met(tube(courbe(c,c+d*.35+[0,0,l*.6],c+d+[0,0,l*.85],n=4),np.linspace(.0085,.0015,9),4),R.choice(M),v=.25)
def horloge(b,x,z,r,y=1.5):
    """enseigne-horloge : cadran emaille, cercle de laiton"""
    La=mat('#c9963c',.3,'grain',2,.15,.2,met=1);N=mat('#1f1a1c',.5)
    with b.pousse((x,y,z),(PI/2,0,0)):
        b.met(lathe([(0,0),(r,0),(r*1.06,.03),(r*1.06,.10),(r*.98,.13),(r*.92,.10),(0,.09)],72),La,v=0);b.met(cyl(r*.92,r*.92,.012,64,.002),motif(vieil_email,e=.8,r=.28,b=.12,coat=.5),(0,0,.09),v=0)
        for i in range(60):a=i*PI/30;g=i%5==0;b.met(boite(r*(.045 if g else .012),r*(.15 if g else .05),.006,.002,1),N,(r*.79*math.sin(a),r*.79*math.cos(a),.104),(0,0,-a),v=0)
        for L,w,a in((.46,.075,-1.35),(.72,.050,.42)):b.met(prisme([(-r*w,-r*.12),(r*w,-r*.12),(r*w*1.25,r*L*.62),(0,r*L),(-r*w*1.25,r*L*.62)],.012,.003),N,(0,0,.125),(0,0,-a),v=0)
        b.met(sph(r*.07,16,(1,1,.5)),La,(0,0,.135),v=0)
def vieil_email():
    g=_tuile(1024,6,6,41);e=np.clip((g-.80)/.03,0,1);return np.array(lin('#f6ecd4'))*(.90+.16*_tuile(1024,3,4,42))[...,None]*(1-e[...,None])+np.array(lin('#6a4a30'))*e[...,None],1-e
def decor_duo(b):
    P=mat('#a39a90',.68,'grain',1.4,.45,.32);b.met(boite(9,8,.06,.01,1),mat('#5d5247',.95,'grain',2,.5,.4),(0,-1.6,.0),v=0);paves(b,-3.6,3.6,-4.6,1.36,.36,P,.10,3,z=.02);mur(b)
    herbe(b,[(-3.4,1.42,.05),(3.4,1.42,.05)],620,2,.22);[herbe(b,[(x,y,.05),(x+.3,y+.1,.05)],42,int(x*9+40),.12) for x,y in((-1.6,-.6),(1.5,.3),(.2,-1.1),(-.9,.8),(1.9,-1.2))]
    horloge(b,.10,3.60,.56);La=mat('#c9963c',.3,'grain',2,.15,.2,met=1)
    with b.pousse((.10,1.46,2.82)):
        b.met(boite(2.1,.08,.40,.03,3),motif(bois_peint,'#7a2f2a','#c9a25a','#8c7a66',.45,e=.5,b=.6,dist=.04,r=.6),v=0);lisere(b,[(-.98,-.05,.14),(.98,-.05,.14),(.98,-.05,-.14),(-.98,-.05,-.14),(-.98,-.05,.14)],La,.012);b.met(texte('HORLOGERIE',.185,.03,'fira-sans-700'),La,(0,-.055,0),v=0)
    lanterne(b,(1.52,1.22,2.30),1,.9);b.met(tube(courbe((1.52,1.52,3.05),(1.52,1.30,3.10),(1.52,1.22,2.86)),.022,8),mat('#1f2a30',.4,met=.5),v=0)
    Bo=motif(bois_peint,'#a8794a','#8c6238','#7a5a3a',.4,e=.7,b=.7,dist=.03,r=.62)
    for x,z,q,a in((-1.42,0,.62,.12),(-1.36,.64,.50,-.18)):
        with b.pousse((x,.86,z+.10),(0,0,a)):
            for k in range(4):[b.met(boite(q,.035,q/4-.015,.008,2),Bo,(0,sy*q/2,(k+.5)*q/4),v=.15) for sy in(-1,1)];[b.met(boite(.035,q,q/4-.015,.008,2),Bo,(sx*q/2,0,(k+.5)*q/4),v=.15) for sx in(-1,1)]
            for sx in(-1,1):b.met(boite(.075,.05,q+.02,.008,2),Bo,(sx*(q/2-.02),-q/2-.02,q/2),v=.1)
            b.met(boite(q*.96,q*.96,.04,.01,2),Bo,(0,0,q-.03),v=0)
def finir(p,w,h,sp):moteur(w,h,sp,False);S.cycles.denoising_quality='HIGH';S.cycles.adaptive_threshold=.015;S.render.threads_mode='FIXED';S.render.threads=int(os.environ.get('FILS',4));S.render.filepath=p;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    n,p=sys.argv[1:3];w,h,sp=[int(x) for x in sys.argv[3:6]] or (1080,1920,96);b=Bati();decor_duo(b) if n=='duo' else (b.box(14,8,.1,mat('#8d8074',.85,'enduit',1),(0,0,-.05)),mur(b));b.fin('mur');lumiere(DOUX);ombres(DOUX['sol'][0])
    if n in('livreur','horlogere'):
        H=Heros2(n,n,'#e9b48e' if n=='livreur' else '#d9a07c',vis=VL if n=='livreur' else VH,mains=('repos','ouvert','index','prise'));H.pose((0,0,0),.22 if n=='livreur' else -.20,1.);H.mine(bouche='coin',so=.25,sod=.5) if n=='livreur' else H.mine(bouche='coin',ouv=.85,so=.1);H.peint()
        lampe('#bcd4ff',26,(2.6,-2.4,2.6),.8);lampe('#ffb36a',30,(1.9,1.0,2.6),.3);cadre((0,-5.0,1.52),(0,0,1.44),25,f=3.2)
    if n=='duo':
        from chut import reveil
        A=Heros2('a','livreur','#e9b48e',vis=VL,mains=('repos','ouvert','index','prise'));B=Heros2('b','horlogere','#d9a07c',vis=VH,mains=('repos','ouvert','index','prise'),taille=.94)
        A.pose((-.62,-.05,.12),.30,1.,tete=(.02,.22,.05));B.pose((.66,.0,.12),-.34,2.,tete=(.0,-.22,-.05));A.main(1,(1.02,-1.42,.42),(1,.4,-.5));A.tenir(1,'prise');A.main(0,(-.28,-1.42,.42),(-1,.4,-.5));A.tenir(0,'prise');B.main(0,(-1.02,-1.15,3.15),(-1,.4,-.5));B.tenir(0,'index');B.main(1,(1.22,-.62,.05),(1,.5,-.2))
        A.mine(bouche='o',bo=.25,ouv=1.2,pup=.72,so=.6,sa=-.6,rx=.55,ry=.25);B.mine(bouche='coin',ouv=.72,rx=-.55,so=.2,sod=.5);A.peint();B.peint();r=reveil()[0];bpy.context.view_layer.update();q=A.root.matrix_world@Vector((.36,-1.58,2.55));r.location=q;r.rotation_euler=(-.05,.06,.30);r.scale=(.62,)*3
        lampe('#ffb55e',34,(1.52,1.0,2.55),.12);lampe('#bcd4ff',40,(2.8,-3,2.4),.9);cadre((.10,-7.6,1.30),(.02,0,1.86),32.5,f=4.5,net=7.3)
    finir(p,w,h,sp)
