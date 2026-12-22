"""Decors denses : facades, boutiques, pavés, feuillages, mobilier urbain. Facade : mur en y=0, regarde -Y."""
from base import *
from scipy.spatial import Voronoi
BLC='#f6efe0'
def vitre(l=0):return lum(['#ffc477','#ffd9a0'][l%2],2.4) if l else mat('#1c2c3c',.06,None,spec=.9,coat=.5)
_vit=None
def feuilles(b,blobs,n,t,c,cc=None,g=1,plat=0):
    """blobs : [(x,y,z,r)] ; feuilles pliees orientees vers l'exterieur, noyau sombre au centre"""
    R=np.random.default_rng(abs(int(g)));B=np.array(blobs,float);w=B[:,3]**2;k=R.choice(len(B),n,p=w/w.sum());d=R.normal(size=(n,3));d[:,2]=d[:,2]*.9+.25;d/=np.linalg.norm(d,axis=1)[:,None];p=B[k,:3]+d*B[k,3:]*R.uniform(.78,1.08,(n,1))
    o=d+R.normal(size=(n,3))*.55;o/=np.linalg.norm(o,axis=1)[:,None];u=np.cross(o,R.normal(size=(n,3)));u/=np.linalg.norm(u,axis=1)[:,None];v=np.cross(o,u);s=t*R.uniform(.65,1.25,(n,1));V=np.stack([p-u*s*.5,p+v*s*.32+o*s*.12,p+u*s*.6,p-v*s*.32+o*s*.12],1).reshape(-1,3);N=np.repeat(d*.65+o*.35,4,0);N/=np.linalg.norm(N,axis=1)[:,None]
    haut=np.clip((p[:,2]-B[:,2].min()+B[:,3].max())/(np.ptp(B[:,2])+2*B[:,3].max()),0,1);q=np.repeat((.62+.55*haut)*R.uniform(.75,1.25,n),4);m=[mat(x,.62,None,var=0,spec=.35) for x in(c,cc or c)];h=int(n*.72)
    for a,z,mm in((0,h,m[0]),(h,n,m[1])):b.met((V[a*4:z*4],N[a*4:z*4],np.arange((z-a)*4).reshape(-1,4)[:,::-1]),mm,v=0,c=q[a*4:z*4])
    if not plat:
        for x,y,z,r in blobs:b.met(sph(r*.84,12),m[0],(x,y,z),v=0,c=.42)
def arbre(b,p,h=4.5,c='#5fa03a',cc='#86bf45',g=1,n=5200):
    R=random.Random(g);T=mat('#6b4a33',.9,'bois',1.4,.8,.35)
    with b.pousse(p,(0,0,R.random()*6)):
        b.met(tube(courbe((0,0,-.1),(.05*h/4,.03,h*.25),(-.04,.06,h*.55)),np.linspace(.17,.09,21)*h/4.5,10),T)
        for i in range(5):a=i*1.26;b.met(tube(courbe((0,.03,h*(.36+.04*i)),(.3*math.cos(a)*h/4,.3*math.sin(a)*h/4,h*.55),(.62*math.cos(a)*h/4,.62*math.sin(a)*h/4,h*.72)),np.linspace(.07,.025,21)*h/4.5,6),T)
        B=[(0,0,h*.8,h*.25)]+[(h*.21*math.cos(a+R.random()),h*.21*math.sin(a+R.random()),h*(.66+.16*R.random()),h*R.uniform(.14,.2)) for a in np.arange(7)*.9]+[(.05,0,h*.97,h*.15)];feuilles(b,B,n,.085*h/2.6,c,cc,g)
def buisson(b,p,r=.45,c='#4f8f35',fl=None,g=1,n=700):
    R=random.Random(g)
    with b.pousse(p):
        B=[(R.uniform(-.5,.5)*r,R.uniform(-.4,.4)*r,r*R.uniform(.45,.75),r*R.uniform(.5,.75)) for _ in range(5)];feuilles(b,B,n,.13*r/.45,c,'#7db33f',g)
        if fl:
            for i in range(int(16*r/.45)):x,y,z,q=R.choice(B);a,e=R.uniform(0,6.28),R.uniform(.1,1.4);fleur(b,(x+q*1.05*math.cos(a)*math.cos(e),y+q*1.05*math.sin(a)*math.cos(e),z+q*1.05*math.sin(e)),.05*R.uniform(.8,1.3),R.choice(fl))
def fleur(b,p,r,c):
    m=mat(c,.55,None,var=0)
    for k in range(5):a=k*1.257;b.met(sph(r*.62,6,(1,1,.55)),m,(p[0]+r*.62*math.cos(a),p[1]+r*.45*math.sin(a),p[2]+r*.4*math.sin(a+1)),v=.1)
    b.met(sph(r*.4,6),mat('#ffd23f',.5),(p[0],p[1]-r*.3,p[2]+r*.25))
def paves(b,x0,x1,y0,y1,t=.3,m=None,h=.07,g=1,j=.022,irr=.33,z=0):
    """pavage irregulier en volume (cellules de Voronoi biseautees, bombees)"""
    R=np.random.default_rng(abs(int(g)));nx,ny=int((x1-x0)/t)+4,int((y1-y0)/t)+4;X,Y=np.meshgrid(np.arange(nx)-1.5,np.arange(ny)-1.5);P=np.stack([X.ravel()+.5*(Y.ravel()%2>1),Y.ravel()],1)+R.uniform(-irr,irr,(nx*ny,2));P=P*t+[x0,y0];v=Voronoi(P);m=m or mat('#a89c8f',.72,'grain',1.3,.35,.3);VV=[];NN=[];FF=[];CC=[];o=0
    for i,r in enumerate(v.point_region):
        q=v.regions[r]
        if -1 in q or not(x0<=P[i,0]<=x1 and y0<=P[i,1]<=y1):continue
        A=v.vertices[q]
        if np.abs(A-P[i]).max()>t*1.6:continue
        s=np.sum(A[:,0]*np.roll(A[:,1],-1)-np.roll(A[:,0],-1)*A[:,1]);A=A if s>0 else A[::-1];A=.72*A+.14*(np.roll(A,1,0)+np.roll(A,-1,0));c=A.mean(0);d=A-c;L=np.linalg.norm(d,axis=1)[:,None];u=d/L;k=len(A);zz=z+R.uniform(-.012,.012);tl=R.uniform(-.03,.03,2);H=[]
        for e,hh,nz in((j,0,0),(j*1.1,h*.6,.25),(j+.018,h*.9,.75),(j+.05,h,1.)):
            w=c+u*np.maximum(L-e,.01);H.append(np.c_[w,zz+hh+(w-c)@tl]);NN.append(np.c_[u*math.sqrt(max(0,1-nz*nz)),np.full(k,nz)])
        VV+=H+[np.array([[c[0],c[1],zz+h*1.06]])];NN.append(np.array([[0,0,1.]]));I=np.arange(k);K=(I+1)%k
        for a in range(3):FF.append(np.stack([o+a*k+I,o+a*k+K,o+(a+1)*k+K,o+(a+1)*k+I],1))
        FF.append(np.stack([o+3*k+I,o+3*k+K,np.full(k,o+4*k),np.full(k,o+4*k)],1));CC.append(np.full(4*k+1,R.uniform(.72,1.2)));o+=4*k+1
    F=np.vstack(FF);tri=F[:,2]==F[:,3];V=np.vstack(VV);N=np.vstack(NN);C=np.concatenate(CC);b.met((V,N,F[~tri]),m,v=0,c=C);b.met((V,N,F[tri][:,:3]),m,v=0,c=C)
def dalles(b,x0,x1,y0,y1,l,w,c='#cdbfae',z=.12,h=.14,g=1):
    R=random.Random(g);m=mat(c,.75,'enduit',1.1,.4,.22);nx=max(1,round((x1-x0)/l));ny=round((y1-y0)/w);dx,dy=(x1-x0)/nx,(y1-y0)/ny
    for i in range(nx):
        for k in range(ny):b.box(dx-.014,dy-.014,h,m,(x0+(i+.5)*dx,y0+(k+.5)*dy,z-h/2+R.uniform(-.006,.006)),(R.uniform(-.006,.006),R.uniform(-.006,.006),0),.018,1,.13)
def tuiles(b,w,l,c='#b5482f',p=(0,0,0),r=(0,0,0),t=.26,g=1,ec=False):
    """pan de toit : x = largeur, monte selon +y ; tuiles qui se chevauchent"""
    m=mat(c,.68,'grain',1.6,.4,.28);R=random.Random(g)
    with b.pousse(p,r):
        b.box(w,l,.06,mat('#4a2f24',.9),(0,l/2,-.05));n=int(w/t);k=int(l/(t*.8))
        base=boite(t*.94,t*1.12,.045,.02,1)
        if ec:V,N,F=base
        else:V,N,F=boite(t*.96,t*1.14,.05,.02,1,4);V=V+np.c_[0*V[:,0],0*V[:,0],.055*np.cos(V[:,0]/t*PI)];N=lisse(V,F)
        for j in range(k):
            for i in range(n+(j%2)):x=-w/2+(i+.5-(j%2)*.5)*w/n;b.met((V,N,F),m,(x+R.uniform(-.006,.006),(j+.5)*l/k,.02+R.uniform(0,.008)),(-.13+R.uniform(-.02,.02),0,R.uniform(-.02,.02)),.2)
def fenetre(b,x,z,w=1.05,h=1.5,vol=None,l=0,bac=None,cad=BLC,g=0,cin=True):
    C=mat(cad,.55,'grain',1.2,.12,.1)
    with b.pousse((x,0,z)):
        b.box(w+.02,.05,h+.02,mat('#0e141b',.8),(0,.1,0));b.met(boite(w,.03,h,.005,1),vitre(l),(0,.05,0),v=.1)
        for q in(-1,1):b.box(.11,.2,h+.22,C,(q*(w/2+.055),-.03,0));b.box(w+.22,.2,.12,C,(0,-.03,q*(h/2+.06)));b.box(w*.24,.04,h*.98,mat('#fff3dc' if not l else '#ffdca8',.9,emit=.7 if l else 0),(q*w*.37,.03,0),v=.1)
        b.box(.055,.09,h,C,(0,0,0));b.box(w,.09,.05,C,(0,0,h*.16));b.box(w+.42,.3,.09,C,(0,-.1,-h/2-.14))
        if cin:b.box(w+.4,.24,.1,C,(0,-.08,h/2+.2));b.box(w+.24,.18,.1,C,(0,-.05,h/2+.13))
        if vol:
            Vm=mat(vol,.6,'bois',1.5,.3,.2)
            for q in(-1,1):
                with b.pousse((q*(w/2+.12+w*.25),-.07,0),(0,0,-q*.06)):
                    for e in(-1,1):b.box(.06,.06,h+.1,Vm,(e*w*.22,0,0));b.box(w*.5,.06,.08,Vm,(0,0,e*(h/2+.01)))
                    b.box(w*.5,.055,.07,Vm);n=int(h/.085)
                    for i in range(n):b.box(w*.42,.03,.07,Vm,(0,.0,-h/2+.06+(i+.5)*(h-.1)/n),(.6,0,0),.008)
        if bac:
            b.box(w+.1,.26,.22,mat('#8d5236',.8,'bois',1.5,.4),(0,-.24,-h/2+.04));R=random.Random(g+int(x*7+z*13));feuilles(b,[((i/4-.5)*w,-.25,-h/2+.2,.13) for i in range(5)],220,.085,'#4d8c33','#79ad3c',g+3,1)
            for i in range(9):fleur(b,((i/8-.5)*w,-.33-R.random()*.06,-h/2+.22+R.random()*.16),.055,bac[i%len(bac)])
def auvent(b,x,z,w,c,c2=BLC,l=1.15):
    n=max(5,round(w/.3));n+=1-n%2;dw=w/n
    for i in range(n):
        m=mat([c,c2][i%2],.8,'toile',.8,.3,.12,sheen=.2);X=x-w/2+(i+.5)*dw;P=courbe((0,0,0),(0,-l*.5,-.2),(0,-l,-.56),n=6);V=[];N=[];F=[]
        for k,q in enumerate(P):
            for s in(-1,1):V+=[(X+s*dw/2,q[1],z+q[2]),(X+s*dw/2,q[1],z+q[2]-.02)];N+=[(0,-.45,.9),(0,.45,-.9)]
        for k in range(len(P)-1):a=k*4;F+=[(a,a+4,a+6,a+2),(a+1,a+3,a+7,a+5)]
        b.met((np.array(V),np.array(N),np.array(F)),m,v=.03);b.met(prisme([(-dw/2,.0),(-dw/2,-.13)]+[(dw/2*math.cos(PI+a*PI/8),-.13+dw*.42*math.sin(PI+a*PI/8)) for a in range(1,8)]+[(dw/2,-.13),(dw/2,0)],.02,.004),m,(X,-l+.01,z-.55),(PI/2,0,0),v=.03)
    I=mat('#3a3a40',.4,met=.6)
    for s in(-1,1):b.met(tube([(x+s*w/2,-l,z-.57),(x+s*w/2,-.02,z-.62)],.018,6),I)
    b.met(tube([(x-w/2,-l,z-.57),(x+w/2,-l,z-.57)],.02,6),I)
def lanterne(b,p,nuit=0,k=1):
    I=mat('#1f2a30',.4,'grain',1,.1,met=.3)
    with b.pousse(p,k=k):
        b.met(cyl(.1,.15,.05,6),I,(0,0,0));b.met(cyl(.2,.05,.16,6),I,(0,0,.42));b.met(sph(.045,8),I,(0,0,.61));b.met(cyl(.11,.165,.36,6,.01),lum('#ffd48a',9 if nuit else 1.4),(0,0,.05))
        for i in range(6):a=i*PI/3;b.met(tube([(.125*math.cos(a),.125*math.sin(a),.05),(.185*math.cos(a),.185*math.sin(a),.42)],.013,5),I)
def lampadaire(b,p,nuit=0,h=3.3):
    I=mat('#1f2a30',.4,'grain',1,.1,met=.3)
    with b.pousse(p):
        b.met(lathe([(0,0),(.21,0),(.21,.08),(.15,.13),(.13,.3),(.16,.36),(.09,.44),(.065,.8),(.055,h*.7),(.085,h*.71),(.085,h*.74),(.05,h*.76),(.045,h),(.0,h)],16),I);lanterne(b,(0,0,h),nuit,1.25)
        for s in(-1,1):b.met(tube(courbe((0,0,h*.75),(s*.22,0,h*.78),(s*.34,0,h*.86),(s*.28,0,h*.92)),.018,6),I)
def banc(b,p,rz=0):
    L=mat('#a4673a',.6,'bois',1.4,.4,.25);I=mat('#23302f',.4,met=.4)
    with b.pousse(p,(0,0,rz)):
        for i in range(4):b.box(1.6,.1,.045,L,(0,-.2+i*.125,.46),b=.015,v=.15)
        for i in range(3):b.box(1.6,.045,.1,L,(0,.27+i*.03,.62+i*.13),(-.2,0,0),.015,1,.15)
        for s in(-1,1):b.met(tube(courbe((s*.68,-.24,0),(s*.68,-.2,.42),(s*.68,.2,.44),(s*.68,.38,.95)),.028,6),I);b.met(tube([(s*.68,.2,.44),(s*.68,.28,0)],.028,6),I);b.met(tube(courbe((s*.68,-.2,.44),(s*.68,-.22,.66),(s*.68,.3,.68)),.024,6),I)
def borne(b,p,c='#d8342c'):
    m=mat(c,.4,'grain',1,.15,.15,coat=.3)
    with b.pousse(p):
        b.met(lathe([(0,0),(.17,0),(.17,.07),(.12,.1),(.12,.55),(.16,.57),(.16,.62),(.13,.65),(.1,.74),(.04,.79),(.04,.84),(0,.85)],18),m)
        for s in(-1,1):b.met(cyl(.055,.055,.1,10),m,(s*.1,0,.45),(0,s*PI/2,0))
        b.met(cyl(.08,.08,.1,12),m,(0,-.09,.4),(PI/2,0,0))
def voiture(b,p,rz,c='#e5533d'):
    C=mat(c,.28,'grain',.8,.02,.05,coat=.9);N=mat('#15161a',.6);Cr=mat('#e4e1da',.18,met=1)
    with b.pousse(p,(0,0,rz)):
        b.met(boite(1.62,3.5,.56,.22,5),C,(0,0,.6),v=0);b.met(boite(1.56,3.3,.2,.08,3),N,(0,0,.34));V,n,F=boite(1.42,1.9,.68,.2,5);k=1-.2*(V[:,2]+.34)/.68;b.met((V*np.c_[k,k*.97,np.ones(len(V))],n,F),C,(0,.22,1.12),v=0)
        V,n,F=boite(1.45,1.62,.42,.1,3);k=1-.15*(V[:,2]+.2)/.42;b.met((V*np.c_[k,k,np.ones(len(V))],n,F),vitre(),(0,.22,1.14),v=0);V,n,F=boite(1.24,1.94,.4,.1,3);b.met((V*np.c_[k,k,np.ones(len(V))],n,F),vitre(),(0,.22,1.14),v=0)
        for y in(-1.76,1.76):b.met(boite(1.6,.12,.15,.05,2),Cr,(0,y,.45))
        for s in(-1,1):
            b.met(sph(.15,14,(1,.5,1)),lum('#fff2cf',2),(s*.55,-1.7,.68));b.met(boite(.24,.08,.14,.03,2),mat('#c21d1d',.25,emit=.5),(s*.58,1.74,.68));b.met(sph(.1,10,(.7,.6,.6)),C,(s*.86,-.5,1.0))
            for y in(-1.1,1.12):b.met(cyl(.34,.34,.22,24,.06),N,(s*.82-(0 if s>0 else 0),y,.34),(0,PI/2,0)) if s<0 else b.met(cyl(.34,.34,.22,24,.06),N,(s*.6,y,.34),(0,PI/2,0));b.met(cyl(.19,.19,.24,18,.03),Cr,((.6 if s>0 else -.83),y,.34),(0,PI/2,0))
        b.met(boite(.5,.03,.13,.01,1),mat('#fff',.5),(0,-1.83,.46));b.met(boite(.7,.05,.14,.04,2),N,(0,-1.75,.66))
def enseigne(b,x,z,w,t,c,ct='#fff4dc',h=.46):
    b.met(boite(w,.12,h+.16,.05,2),mat(c,.5,'bois',1.2,.2,.12),(x,-.12,z));b.met(boite(w-.1,.02,h+.05,.01,1),mat(c,.5,var=0),(x,-.18,z),c=.8);g=texte(t,h*.62,.06);k=min(1,(w-.3)/np.ptp(g[0][:,0]));b.met((g[0]*k,g[1],g[2]),mat(ct,.35,coat=.4),(x,-.2,z),v=0)
def boutique(b,w,c,t,cs,av,g=0,nuit=0,etal=None):
    """rez-de-chaussee commercial, hauteur 3 m"""
    M=mat(c,.5,'bois',1.3,.25,.14);M2=mat(c,.5,'bois',1.3,.25,.14);R=random.Random(g);l=w-1.5
    b.box(w,.24,.45,M,(0,-.06,.225));
    for x in(-w/2+.12,w/2-.12,-w/2+l+.16):b.box(.24,.28,2.75,M2,(x,-.08,1.37));b.box(.3,.34,.2,M2,(x,-.09,.12));b.box(.3,.34,.12,M2,(x,-.09,2.62))
    X=-w/2+l/2+.14;b.box(l-.3,.05,1.9,vitre(),(X,.1,1.45)) if 0 else None
    b.box(l-.2,1.2,.04,mat('#7a4a2c',.7,'bois',1.4),(X,.62,.52));b.box(l,.06,2.3,mat('#e8b878',.9,emit=.9 if not nuit else 2.4),(X,1.2,1.5));b.box(l,1.2,.05,mat('#fff0d0',.9,emit=.6),(X,.6,2.55))
    for i in range(max(2,int(l/.8))):b.box(.045,.09,2.1,M,(X-l/2+(i)*l/max(2,int(l/.8)),-.02,1.5))
    b.box(l,.09,.07,M,(X,-.02,2.0))
    for i in range(int(l/.33)):
        x=X-l/2+.28+i*.33;k=R.random()
        if etal=='pain':
            m=mat(['#c9803a','#d99a4e','#b56a2c'][i%3],.65,'grain',2,.5,.3);b.met(sph(.15,12,(1.1,.8,.62)),m,(x,.35,.62));b.met(sph(.13,12,(.55,.55,1.9)),m,(x,.75,.85),(.3,0,k));b.met(sph(.12,10,(1.2,.8,.6)),m,(x,.9,1.5))
        else:b.met([boite(.24,.24,.24+.2*k,.05,2),sph(.14,12),cyl(.12,.09,.3,12)][i%3],mat(['#e5533d','#3f9d8a','#f0b93a','#7a5bd0','#f3ead8'][(i*3+g)%5],.5),(x,.4,.68));b.met([sph(.12,12),boite(.2,.2,.32,.04,2)][i%2],mat(['#f0b93a','#4d8fd0','#e88aa8'][(i+g)%3],.5),(x,.85,1.5))
    b.box(l-.2,.35,.03,mat('#7a4a2c',.7,'bois',1.4),(X,.88,1.34));xd=w/2-.72
    b.box(.98,.1,2.3,mat(cs,.45,'bois',1.3,.25),(xd,.06,1.2));b.box(.66,.12,1.35,vitre(),(xd,.04,1.5));b.box(.05,.16,1.35,mat(cs,.45),(xd,.03,1.5));b.met(sph(.05,10),mat('#e8c25a',.25,met=1),(xd-.38,-.03,1.1));b.box(1.15,.5,.1,mat('#b9ab99',.8,'grain',1),(xd,-.16,.05))
    enseigne(b,0,2.96,w-.1,t,cs)
    if av:auvent(b,-.75+.05,2.62,l+.1,av)
def facade(b,p,rz=0,w=5.6,et=2,c='#f0c07a',tx='enduit',t=None,cb='#2f6f68',cs='#1f4f4a',av='#d8433f',vol='#3f7f86',toit='#a8452f',bac=('#e8453c','#ff8fa8','#fff'),g=1,nuit=0,etal=None,balcon=False,d=5,lierre=False,combles=True,taux=.25):
    H=3.2+et*2.7;R=random.Random(g);P=mat(BLC,.7,'grain',1.2,.2,.12);M=mat(c,.85,tx,.36 if tx=='enduit' else .3,.6 if tx=='enduit' else .9,.2 if tx=='enduit' else .42)
    with b.pousse(p,(0,0,rz)):
        b.box(w,d-.0,H-2.7,M,(0,d/2+.0,2.7+(H-2.7)/2),b=.02,v=0) if t else b.box(w,d,H,M,(0,d/2,H/2),b=.02,v=0)
        if t:
            b.box(w,d-1.3,2.75,M,(0,1.3+(d-1.3)/2,1.37),v=0)
            for s in(-1,1):b.box(.12,1.4,2.75,M,(s*(w/2-.06),.7,1.37),v=0)
            boutique(b,w,cb,t,cs,av,g,nuit,etal)
        else:b.box(w+.1,d+.1,.5,mat('#a39585',.85,'enduit',1,.5),(0,d/2,.25));fenetre(b,-w*.27,1.55,1.05,1.5,vol,nuit and R.random()<.6,bac,g=g);fenetre(b,w*.27,1.55,1.05,1.5,vol,nuit and R.random()<.6,bac,g=g+1);b.box(1.2,.2,2.4,P,(0,-.02,1.2));b.box(.95,.2,2.15,mat(cs,.5,'bois',1.3,.3),(0,-.06,1.1));b.met(sph(.05,10),mat('#e8c25a',.25,met=1),(.33,-.2,1.05))
        for i in range(et):
            z=3.2+i*2.7;n=2 if w<5 else 3;b.box(w+.12,.24,.16,P,(0,-.06,z+.06))
            for k in range(n):
                x=(k-(n-1)/2)*w/n*1.02;li=1 if nuit and R.random()<.55 else (1 if R.random()<taux*.3 else 0)
                fenetre(b,x,z+1.38,.92,1.42,vol if n<3 or i%2==0 else None,li,bac if (i+k+g)%2==0 else None,g=g+i*5+k)
                if balcon and i==0:
                    I=mat('#22272c',.45,met=.4);b.box(1.5,.6,.09,P,(x,-.36,z+.42))
                    for q in range(11):b.met(tube([(x-.7+q*.14,-.62,z+.46),(x-.7+q*.14,-.62,z+1.0)],.012,5),I)
                    b.met(tube([(x-.72,-.05,z+1.0),(x-.72,-.62,z+1.0),(x+.72,-.62,z+1.0),(x+.72,-.05,z+1.0)],.02,6),I)
        for s in(-1,1):
            for i in range(int((H-3.2)/.34)):b.box(.34 if i%2 else .24,.1,.32,P,(s*(w/2-(.17 if i%2 else .12)),-.03,3.4+i*.34),v=.12)
        b.box(w+.3,.42,.16,P,(0,-.13,H+.02));b.box(w+.5,.56,.12,P,(0,-.2,H+.16))
        for i in range(int(w/.3)):b.box(.13,.2,.15,P,(-w/2+.15+i*.3,-.22,H-.12),b=.01)
        if combles:
            tuiles(b,w+.3,2.5,toit,(0,-.32,H+.2),(1.12,0,0),g=g,ec=g%2)
            b.box(w,d-1,2.2,M,(0,d/2+.8,H+1.1),v=0)
            for x in((-w*.25,w*.25) if w>5 else(0,)):
                with b.pousse((x,-.05,H+1.15)):fenetre(b,0,0,.7,.95,None,1 if nuit and R.random()<.6 else 0,cin=False);b.box(1.05,1.2,1.35,M,(0,.66,.0),v=0);b.box(1.35,1.5,.1,mat('#4a5560',.5,met=.3),(0,.45,.74),(-.06,0,0))
            b.box(.7,.7,1.6,mat('#a4563d',.85,'brique',.3,.8,.4),(w*.36,d*.45,H+2.9));b.box(.84,.84,.12,P,(w*.36,d*.45,H+3.72));[b.met(cyl(.1,.08,.34,10),mat('#b8603c',.8),(w*.36+q,d*.45,H+3.78)) for q in(-.17,.17)]
        b.met(tube([(w/2-.12,-.1,H),(w/2-.12,-.1,.3),(w/2-.12,-.24,.1)],.05,8),mat('#5c6a70',.45,met=.4))
        if lierre:B=[(-w/2+.15+.35*math.sin(i*1.3)+R.uniform(-.2,.2),-.03,.3+i*.33,R.uniform(.16,.3)) for i in range(int(H/.34))]+[(-w/2+.5+i*.3,-.02,H*.72+.3*math.sin(i),.24) for i in range(6)];feuilles(b,B,2600,.12,'#3f7a30','#6fa63a',g)
        for x in(-w/2+.25,):lanterne(b,(x,-.32,2.35),nuit,.7);b.met(tube([(x,0,2.9),(x,-.32,2.86),(x,-.32,2.78)],.014,5),mat('#1f2a30',.4))
def guirlande(b,a,c,fl=.7,n=17,ampoules=0):
    a,c=np.array(a,float),np.array(c,float);P=[a+(c-a)*u-np.array([0,0,1])*fl*4*u*(1-u) for u in np.linspace(0,1,n*2+1)];b.met(tube(P,.01,4),mat('#3a3030',.8));K=['#e5453a','#f5c132','#2f9a8c','#f7efdf','#e87aa0']
    for i in range(n):
        q=P[i*2+1]
        if ampoules:b.met(sph(.05,8,(1,1,1.3)),lum('#ffc56a',14),q-[0,0,.07]);continue
        d=(c-a)/np.linalg.norm(c-a);V=np.array([q-d*.15,q+d*.15,q-[0,.06,.34]]);N=np.tile(np.cross(d,[0,0,1]),(3,1));b.met((V,N,np.array([[0,2,1]])),mat(K[i%5],.8,'toile',1,.2,sheen=.2),v=.05)
def nuage(p,k=1,g=1):
    R=random.Random(g);P=[(lambda V,N,F:(V+[x,R.uniform(-.4,.4),.15*R.random()+z],N,F))(*sph(r,18)) for x,z,r in[(-1.9,0,.7),(-1.05,.32,1.0),(0,.55,1.25),(1.05,.3,.95),(1.9,.02,.65),(.5,.95,.8),(-.5,.9,.75)]];b=Bati();V,N,F=sculpte(P,.12,4,.09,1.6);V[:,2]=np.maximum(V[:,2],-.18);b.met((V,N,F),mat('#ffffff',1,emit=.25),v=0);o=b.fin('nuage');o.location=p;o.scale=(k,)*3;o.visible_shadow=False;return o
_touffe={}
def pelouse(x0,x1,y0,y1,trous=(),c='#6faa35',h=.13,g=1,pas=1.):
    """brins d'herbe reels, par carres instancies"""
    if (c,h) not in _touffe:
        L=[]
        for k in range(3):
            R=np.random.default_rng(k);n=int(1500*pas*pas);p=np.c_[R.uniform(-.55,.55,(n,2))*pas,np.zeros(n)];a=R.uniform(0,2*PI,n);H=h*R.uniform(.5,1.35,n);w=.011*R.uniform(.8,1.5,n);d=np.c_[np.cos(a),np.sin(a),0*a];e=np.c_[-np.sin(a),np.cos(a),0*a];f=R.uniform(.15,.7,n)*H;up=np.array([0,0,1.])
            q=[p-d*w[:,None],p+d*w[:,None],p+d*w[:,None]*.7+e*(f*.3)[:,None]+up*(H*.6)[:,None],p-d*w[:,None]*.7+e*(f*.3)[:,None]+up*(H*.6)[:,None],p+e*f[:,None]+up*H[:,None]];V=np.stack(q,1).reshape(-1,3);N=np.repeat(e*.25+up*.95,5,0);i=np.arange(n)[:,None]*5;b=Bati();C=np.tile([.45,.45,1,1,1.3],n)*np.repeat(R.uniform(.75,1.25,n),5);m=mat(c,.6,None,var=0,spec=.3);b.met((V,N,i+[[0,1,2,3]]),m,v=0,c=C);b.met((V,N,i+[[3,2,4]]),m,v=0,c=C)
            for j in range(7):fleur(b,(R.uniform(-.5,.5)*pas,R.uniform(-.5,.5)*pas,h*1.1),.028,['#fff','#ffd84a','#fff'][j%3])
            o=b.fin('touffe');o.location=(0,-500,0);L.append(o.data)
        _touffe[(c,h)]=L
    R=random.Random(g);nx,ny=int((x1-x0)/pas),int((y1-y0)/pas)
    for i in range(nx):
        for k in range(ny):
            x,y=x0+(i+.5)*pas,y0+(k+.5)*pas
            if any(a<x<c_ and b_<y<d for a,c_,b_,d in trous):continue
            o=D.objects.new('h',R.choice(_touffe[(c,h)]));COL.objects.link(o);o.location=(x,y,0);o.rotation_euler=(0,0,R.randrange(4)*PI/2)
def barriere(b,a,c,col=BLC,h=.85):
    a,c=np.array([*a,0][:3],float),np.array([*c,0][:3],float);L=np.linalg.norm(c-a);r=math.atan2(c[1]-a[1],c[0]-a[0]);m=mat(col,.6,'bois',1.5,.35,.15);n=int(L/.17)
    with b.pousse(a,(0,0,r)):
        for z in(.28,.62):b.box(L,.04,.08,m,(L/2,.035,z))
        for i in range(n+1):b.met(prisme([(-.055,0),(.055,0),(.055,h-.09),(0,h),(-.055,h-.09)],.03,.01),m,(i*L/n,0,0),(PI/2,0,b.r.uniform(-.02,.02)),v=.1)
def instance(o,p,rz=0):q=D.objects.new(o.name+'i',o.data);COL.objects.link(q);q.location=p;q.rotation_euler=(0,0,rz);return q
