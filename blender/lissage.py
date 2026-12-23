"""Anticrenelage des contours nets d'un rendu a peu d'echantillons : moyenne le long du bord, la ou le bord est regulier (ni gouttes, ni pointes)."""
import cv2,numpy as np
def lisse(a):
    f=a.astype(np.float32);g=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),1.0)
    gx=cv2.Sobel(g,cv2.CV_32F,1,0)/8;gy=cv2.Sobel(g,cv2.CV_32F,0,1)/8;b=lambda x:cv2.GaussianBlur(x,(0,0),2.6)
    xx,yy,xy=b(gx*gx),b(gy*gy),b(gx*gy);an=.5*np.arctan2(2*xy,xx-yy);tx,ty=-np.sin(an),np.cos(an)
    co=np.hypot(xx-yy,2*xy)/(xx+yy+1.);m=np.sqrt(xx+yy);q=(np.clip((co-.80)/.15,0,1)*np.clip((m-1.5)/3,0,1))[...,None]
    y,x=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32);s=f*0;W=0
    for k,w in((-3,.5),(-2,.8),(-1,1),(0,1),(1,1),(2,.8),(3,.5)):s+=w*cv2.remap(f,x+k*tx,y+k*ty,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);W+=w
    return np.clip(f+(s/W-f)*q,0,255).astype(np.uint8)
