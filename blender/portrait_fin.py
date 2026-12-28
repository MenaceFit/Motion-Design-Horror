"""Finition du portrait : halo, braises, etalonnage, vignette. python portrait_fin.py brut.png final.png [apercu.png]"""
import sys,cv2,numpy as np
I=cv2.imread(sys.argv[1])[...,::-1].astype(np.float32)/255;n=I.shape[0];k=n/1024;g=lambda a,s:cv2.GaussianBlur(a,(0,0),s*k);L=lambda a:a@np.array([.21,.72,.07],np.float32)
y,x=np.mgrid[0:n,0:n].astype(np.float32)/n-.5;d=np.hypot(x,y)*2
R,G,B=I[...,0],I[...,1],I[...,2];cy=np.clip((np.minimum(G,B)-.62)/.3,0,1)*np.clip((B-R)*5-.10,0,1)                       # les traits de lumiere seuls
h=np.stack([cy*.02,cy*.62,cy],2);I=1-(1-I)*(1-np.clip(g(h,3)*.75+g(h,10)*.95+g(h,34)*1.1,0,1));I+=cy[...,None]*np.array([.05,.08,.10],np.float32)
c=np.clip(I-.72,0,1);I=1-(1-I)*(1-np.clip(g(c,14)*.55+g(c,50)*.55,0,1))                                                    # halo doux
r=np.random.default_rng(12);E=np.zeros((n,n,3),np.float32)                                                                 # braises : fines, floues au premier plan
for i in range(90):
    a=r.uniform(0,6.283);q=r.uniform(.74,1.02)*n/2;p=np.array([n/2+np.cos(a)*q,n/2+np.sin(a)*q]);t=r.uniform(.8,2.3)*k*(1.7 if i%15==0 else 1);v=np.array([r.uniform(-.5,.9),-1.])*r.uniform(2,9)*t;co=np.array([1.,r.uniform(.34,.66),.10]) if i%4 else np.array([.10,.72,1.]);f=.33 if i%15==0 else r.uniform(.5,1)
    cv2.line(E,tuple(int(z*16) for z in p),tuple(int(z*16) for z in p+v),tuple(float(z) for z in co*f),max(1,int(round(t*1.5))),cv2.LINE_AA,4)
E=g(E,.7);I=1-(1-np.clip(I,0,1))*(1-np.clip(E+g(E,5)*1.8+g(E,16)*1.6,0,1))
l=L(I)[...,None];I=I+(I-g(I,1.1))*.55+(l-g(l[...,0],26)[...,None])*.16                                                        # nettete et relief
I=np.clip(I,0,1);I=I*.80+(I*I*(3-2*I))*.20;l=L(I)[...,None];I=l+(I-l)*1.10;I=I*(1-.42*np.clip((d-.66)/.6,0,1)**1.5)[...,None]
s=(1-l)**3;I=np.clip(I+s*np.array([-.008,.004,.018],np.float32),0,1);cv2.imwrite(sys.argv[2],(I*255+.5).astype('u1')[...,::-1])
if len(sys.argv)>3:                                                                                                       # apercu dans le rond, trois tailles
    P=np.zeros((700,1180,3),np.float32);X=20
    for w in(660,300,100):q=cv2.resize(I,(w,w),interpolation=cv2.INTER_AREA);yy,xx=np.mgrid[0:w,0:w]-w/2+.5;m=np.clip(w/2-np.hypot(xx,yy),0,1)[...,None];Y=350-w//2;P[Y:Y+w,X:X+w]=q*m;X+=w+35
    cv2.imwrite(sys.argv[3],(P*255).astype('u1')[...,::-1])
