"""Visage dessine, anime image par image (skia). dessine(**etat) -> RGBA float (h,l,4), origine en bas, pret pour une image Blender."""
import skia,numpy as np,math
N=640;K='#1d1216'
def _c(h,a=1.):h=h.lstrip('#');return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*a))
def _tr(c,w):return skia.Paint(AntiAlias=True,Color=_c(c),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def _pl(c,a=1.):return skia.Paint(AntiAlias=True,Color=_c(c,a))
def _ch(d):return skia.Path() if not d else skia.ParsePath.FromSVGString(d) if hasattr(skia.ParsePath,'FromSVGString') else None
BASE=dict(ouv=1.,ouvd=None,rx=0.,ry=0.,pup=1.,so=0.,sa=0.,sod=None,sad=None,bouche='plat',bo=.5,joue=.35,sueur=0.,cil=0,iris=None,levre=None,poch=0.,taches=0,sourc='#8a5a22',es=.055,hy=.0,larme=0.,ride=0.,blanc='#ffffff',fard=None,moust=None,fin=0,paup=None,toon=0)
def _fl(c,a,s):return skia.Paint(AntiAlias=True,Color=_c(c,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s))
def iris_fin(cv,px,py,r,E,x,t,w,h):
    """iris rayonnant : anneau sombre, fibres, couronne claire, pupille, reflet de fenetre"""
    R=r*1.42;c=E['iris'] or '#6b4327';cv.drawCircle(px,py,R*1.05,_pl(K));cv.drawCircle(px,py,R*.97,_pl(c));k=np.random.default_rng(5)
    cv.save();q=skia.Path();q.addCircle(px,py,R*.97);cv.clipPath(q,True);cv.drawCircle(px,py+R*.55,R*.80,_fl('#ffffff',.42,R*.28))
    for i in range(46):
        a=i*2*math.pi/46+k.uniform(-.04,.04);l=k.uniform(.66,.98);z=skia.Paint(AntiAlias=True,Color=_c('#ffffff' if i%2 else K,k.uniform(.10,.30)),Style=skia.Paint.kStroke_Style,StrokeWidth=R*.045);cv.drawLine(px+math.cos(a)*R*.42,py+math.sin(a)*R*.42,px+math.cos(a)*R*l,py+math.sin(a)*R*l,z)
    cv.drawCircle(px,py-R*.75,R*.75,_fl(K,.38,R*.22));cv.restore();cv.drawCircle(px,py,R*.47*E.get('pupille',1.),_pl('#0d0709'))
    cv.save();cv.rotate(-8,px,py);cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px-R*.60,py-R*.66,R*.44,R*.50),R*.12,R*.12),_pl('#ffffff'));cv.restore();cv.drawCircle(px+R*.42,py+R*.42,R*.13,_pl('#ffffff',.8))
    cv.drawRect(skia.Rect.MakeXYWH(x-w,t-6,2*w,h*.36),_fl('#3a2438',.42,9))
def contour_fin(cv,p,x,y,s,w,h,t,b,E,o):
    """paupiere a trait plein et delie, cils effiles, pli, ombre douce, caroncule"""
    u=skia.Path();u.moveTo(x-w-3,y+8);u.cubicTo(x-w*.86,t-4,x+w*.86,t-4,x+w+3,y+8);u.cubicTo(x+w*.80,t+11,x-w*.80,t+11,x-w-3,y+8);cv.drawPath(u,_pl(K));cv.drawPath(u,_tr(K,3.5));q=_tr(K,3.2);q.setAlphaf(.55);cv.drawPath(p,q)
    cv.drawCircle(x-s*(w-9),y+7,5,_pl('#e79a8c'))
    v=skia.Path();v.moveTo(x-w*.86,t+4);v.quadTo(x,t-30,x+w*.86,t+4);q=_tr(E['paup'] or '#7a3d2c',5);q.setAlphaf(.55);cv.drawPath(v,q);cv.drawPath(v,skia.Paint(AntiAlias=True,Color=_c(E['paup'] or '#7a3d2c',.22),Style=skia.Paint.kStroke_Style,StrokeWidth=22,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)))
    for i in range(5 if E['cil'] else 3):                 # cils effiles, vers l'exterieur
        a=s*(w-1-i*13);yy=y+4-(1-(abs(a)/w)**2)*h*.86;L=(30 if E['cil'] else 17)*(1-.10*i);d=skia.Path();d.moveTo(x+a-4*s,yy+3);d.quadTo(x+a+s*L*.5,yy-L*.25,x+a+s*L*.85,yy-L*.85);d.quadTo(x+a+s*L*.25,yy-L*.35,x+a-10*s,yy-3);d.close();cv.drawPath(d,_pl(K))
def sourcil_fin(cv,x,s,by,dy,E):
    """sourcil en poils orientes"""
    k=np.random.default_rng(3);A=np.array([x-s*50,by+dy+4]);B=np.array([x+s*10,by-16-dy*.2]);C=np.array([x+s*66,by-dy+8])
    for i in range(64):
        u=k.uniform(0,1);P=(1-u)**2*A+2*u*(1-u)*B+u*u*C;T=2*(1-u)*(B-A)+2*u*(C-B);T/=np.linalg.norm(T);N_=np.array([T[1],-T[0]]);N_*=np.sign(-N_[1]) or 1;e=11*(1-u)**.35+2.5;P=P+N_*k.uniform(-e,e)*.72;L=k.uniform(15,25);D_=T*.92+N_*(.55*(1-u)-.1);Q=P+D_*L;z=_tr(E['sourc'],k.uniform(3.4,5.4));z.setAlphaf(k.uniform(.75,1));cv.drawLine(float(P[0]),float(P[1]),float(Q[0]),float(Q[1]),z)
def sourcil_toon(cv,x,s,by,dy,E):
    """sourcil d'encre : epais au nez, effile vers la tempe"""
    by-=16;a=(x-s*74,by+dy*1.25);b=(x+s*8,by-22-dy*.1);c=(x+s*96,by-dy*.7+12);e=17;p=skia.Path();p.moveTo(a[0],a[1]-e);p.quadTo(b[0],b[1]-e,c[0],c[1]-2);p.lineTo(c[0]+s*2,c[1]+3);p.quadTo(b[0],b[1]+e*.9,a[0]-s*2,a[1]+e);p.close();cv.drawPath(p,_pl(E['sourc']));cv.drawPath(p,_tr(E['sourc'],5))
def oeil(cv,x,y,s,E,o):
    """s=-1 gauche ecran ; o = ouverture (0 ferme, 1 normal, 1.35 ecarquille)"""
    w=60*(1+.10*max(0,o-1));h=66*max(o,0)
    if o<.10:
        p=skia.Path();p.moveTo(x-w,y+4);p.quadTo(x,y+30,x+w,y+4);cv.drawPath(p,_tr(K,13))
        if E['cil']:
            for i in range(3):cv.drawLine(x+s*(w-10-i*18),y+12+i*4,x+s*(w+12-i*16),y+30+i*5,_tr(K,8))
        return
    p=skia.Path();t=y-h*.92;b=y+h*(.62+.25*max(0,o-.6));p.moveTo(x-w,y+6);p.cubicTo(x-w*.86,t-4,x+w*.86,t-4,x+w,y+6);p.cubicTo(x+w*.80,b+10,x-w*.80,b+10,x-w,y+6);p.close()
    if E['fard']:
        q=skia.Paint(AntiAlias=True,Color=_c(E['fard'],.6),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9));cv.drawOval(skia.Rect.MakeXYWH(x-w*1.1,t-26,w*2.2,h*1.1),q)
    cv.drawPath(p,_pl(E['blanc']));cv.save();cv.clipPath(p,True)
    cv.drawRect(skia.Rect.MakeXYWH(x-w,t-6,2*w,h*.30),_pl('#7c6f95',.30))
    r=34*E['pup'];px=x+E['rx']*30;py=y-6+E['ry']*26
    if E['fin']:iris_fin(cv,px,py,r,E,x,t,w,h)
    elif E['iris']:cv.drawCircle(px,py,r*1.12,_pl(K));cv.drawCircle(px,py,r*.98,_pl(E['iris']));cv.drawCircle(px,py,r*.5,_pl(K))
    else:cv.drawCircle(px,py,r,_pl(K))
    if not E['fin']:cv.drawCircle(px-r*.34,py-r*.38,r*.30,_pl('#ffffff'))
    if not E['fin']:cv.drawCircle(px+r*.36,py+r*.34,r*.13,_pl('#ffffff',.85))
    cv.restore()
    if E['fin']:contour_fin(cv,p,x,y,s,w,h,t,b,E,o);return
    u=skia.Path();u.moveTo(x-w-2,y+7);u.cubicTo(x-w*.86,t-4,x+w*.86,t-4,x+w+2,y+7);cv.drawPath(u,_tr(K,14));q=_tr(K,5);q.setAlphaf(.75);cv.drawPath(p,q)
    if o<.8:v=skia.Path();v.moveTo(x-w*.8,t-13);v.quadTo(x,t-34,x+w*.8,t-13);q=_tr(K,4);q.setAlphaf(.5);cv.drawPath(v,q)
    if E['cil']:
        for i in range(3):cv.drawLine(x+s*(w-2-i*15),y+2-i*h*.22,x+s*(w+24-i*12),y-16-i*h*.32,_tr(K,9-i))
    if E['poch']:
        for k in(0,1):v=skia.Path();v.moveTo(x-w*.6,b+16+k*13);v.quadTo(x,b+34+k*13,x+w*.6,b+16+k*13);q=_tr('#5a3f58',5-k);q.setAlphaf(E['poch']);cv.drawPath(v,q)
def oeil_toon(cv,x,y,s,E,o):
    """oeil d'album : amande blanche cernee de noir, petite pupille, paupiere plate quand il se moque"""
    w=88*(1+.07*max(0,o-1));h=84*max(1,o)
    if o<.12:
        p=skia.Path();p.moveTo(x-w*.86,y+6);p.quadTo(x,y+34,x+w*.86,y+6);cv.drawPath(p,_tr(K,12))
        if E['cil']:[cv.drawLine(x+s*(w*.80-i*17),y+14+i*5,x+s*(w*1.02-i*15),y+32+i*5,_tr(K,8)) for i in(0,1)]
        return
    p=skia.Path();p.moveTo(x-w,y+5);p.cubicTo(x-w*.52,y-h*1.16,x+w*.52,y-h*1.16,x+w,y+5);p.cubicTo(x+w*.48,y+h*.92,x-w*.48,y+h*.92,x-w,y+5);p.close();co=0<o<.92;cv.save()
    if co:                                                                                          # paupiere : une coupe nette, penchee par l'humeur
        yl=y-h*.80+(1-o)*h*1.38;d=E['sa']*8*s*-1;c=skia.Path();c.moveTo(x-w-30,yl-d);c.lineTo(x+w+30,yl+d);c.lineTo(x+w+30,y+200);c.lineTo(x-w-30,y+200);c.close();cv.save();cv.clipPath(c,True)
    cv.drawPath(p,_pl(E['blanc']));cv.save();cv.clipPath(p,True);r=27*E['pup'];px=x+E['rx']*38;py=y-3+E['ry']*24+(10 if co else 0)*(1-o)
    if E['iris']:cv.drawCircle(px,py,r*1.62,_pl(K));cv.drawCircle(px,py,r*1.36,_pl(E['iris']))
    cv.drawCircle(px,py,r,_pl('#0d0709'));cv.drawCircle(px-r*.34,py-r*.40,max(3.2,r*.30),_pl('#ffffff'))
    cv.restore();cv.drawPath(p,_tr(K,9))
    if co:cv.restore();cv.save();cv.clipPath(p,True);q=_tr(K,15);cv.drawLine(x-w-30,yl-d,x+w+30,yl+d,q)
    cv.restore()
    if not co:u=skia.Path();u.moveTo(x-w,y+5);u.cubicTo(x-w*.52,y-h*1.16,x+w*.52,y-h*1.16,x+w,y+5);cv.drawPath(u,_tr(K,14))
    if E['cil']:
        for i in(0,1):a=w*(.98-.24*i);yy=y+2-i*h*.36;cv.drawLine(x+s*a,yy,x+s*(a+24),yy-20,_tr(K,10))
def bouche(cv,E,x=320,y=462):
    m=E['bouche'];o=E['bo'];t=_tr(K,11);L=E['levre']
    def ch(*d):
        p=skia.Path();p.moveTo(*d[0])
        for q in d[1:]:(p.quadTo if len(q)==4 else p.cubicTo if len(q)==6 else p.lineTo)(*q)
        return p
    if L and m in('plat','sourire','coin'):cv.drawPath(ch((x-44,y),(x-20,y-24,x,y-12),(x+20,y-24,x+44,y),(x,y+34,x-44,y)),_pl(L));cv.drawPath(ch((x-50,y-(4 if m!='plat' else 0)),(x,y+(14 if m!='plat' else 4),x+50,y-(10 if m=='coin' else 4))),_tr('#5d0f22',6));return
    if m=='plat':cv.drawPath(ch((x-36,y),(x,y+4*o,x+36,y-2)),t)
    elif m=='sourire':cv.drawPath(ch((x-52,y-10),(x,y+34,x+52,y-10)),t)
    elif m=='coin':cv.drawPath(ch((x-40,y+6),(x+18,y+20,x+54,y-20)),t);cv.drawPath(ch((x+46,y-28),(x+60,y-22,x+62,y-8)),_tr(K,7))
    elif m=='triste':cv.drawPath(ch((x-44,y+14),(x,y-22,x+44,y+14)),t)
    elif m=='vague':cv.drawPath(ch((x-58,y+4),(x-44,y-18,x-29,y),(x-14,y+18,x,y),(x+14,y-18,x+29,y),(x+44,y+18,x+58,y-2)),t)
    elif m=='o':r=skia.Rect.MakeXYWH(x-26-8*o,y-22-24*o,52+16*o,48+52*o);cv.drawOval(r,_pl('#4a101c'));cv.save();q=skia.Path();q.addOval(r);cv.clipPath(q,True);cv.drawOval(skia.Rect.MakeXYWH(x-30,y+6+18*o,60,50),_pl('#d9606c'));cv.restore();cv.drawOval(r,t)
    elif m in('ouvert','cri'):
        w,h=(74,36+66*o) if m=='ouvert' else (70,70+70*o);p=ch((x-w,y-16),(x,y-(2 if m=='ouvert' else 34),x+w,y-16),(x+w*.94,y+h,x,y+h),(x-w*.94,y+h,x-w,y-16)) if m=='ouvert' else ch((x-w*.8,y-10),(x,y-64,x+w*.8,y-10),(x+w*1.1,y+h,x,y+h),(x-w*1.1,y+h,x-w*.8,y-10))
        cv.drawPath(p,_pl('#4a101c'));cv.save();cv.clipPath(p,True);cv.drawOval(skia.Rect.MakeXYWH(x-46,y+h-44,92,60),_pl('#d9606c'));cv.drawRect(skia.Rect.MakeXYWH(x-w,y-50 if m=='cri' else y-24,2*w,(30 if m=='cri' else 26)),_pl('#ffffff'));cv.restore();cv.drawPath(p,_tr(L or K,12 if L else 11))
    elif m=='dents':                                     # grimace crispee
        r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-68,y-24,136,46+14*o),20,20);cv.drawRRect(r,_pl('#ffffff'))
        for i in range(1,6):cv.drawLine(x-68+i*22.7,y-22,x-68+i*22.7,y+20+14*o,_tr(K,4))
        cv.drawLine(x-66,y-1+7*o,x+66,y-1+7*o,_tr(K,4));cv.drawRRect(r,t)
    elif m=='large':                                     # sourire de rokurokubi : d'une joue a l'autre
        w=120+88*o;h=26+92*o;p=ch((x-w,y-34-30*o),(x-w*.4,y+4,x,y+4),(x+w*.4,y+4,x+w,y-34-30*o),(x+w*.72,y+h,x,y+h),(x-w*.72,y+h,x-w,y-34-30*o));cv.drawPath(p,_pl('#3a0712'));cv.save();cv.clipPath(p,True)
        for i in range(-9,10):
            a=x+i*w/8.2;yy=y+4-(34+30*o)*(abs(i)/8.2)**2*.98
            q=ch((a-w/16.4,yy-24),(a+w/16.4,yy-24),(a+w/17,yy+h*.30),(a,yy+h*.44,a-w/17,yy+h*.30));cv.drawPath(q,_pl('#fff8ea'));cv.drawPath(q,_tr('#3a0712',3.4))
        cv.drawOval(skia.Rect.MakeXYWH(x-w*.36,y+h*.62,w*.72,h*.7),_pl('#c8404f'));cv.restore();cv.drawPath(p,_tr(L or K,11))
    elif m=='mache':cv.drawPath(ch((x-30,y+4*math.sin(o*6.3)),(x,y+16,x+30,y-4*math.sin(o*6.3))),t);cv.drawOval(skia.Rect.MakeXYWH(x+40,y-16,34,34),_pl('#e8836b',.35))
def dessine(**k):
    E={**BASE,**k};H_=2 if E['fin'] else 1;sf=skia.Surface(N*H_,N*H_);cv=sf.getCanvas();cv.clear(skia.ColorTRANSPARENT);cv.scale(H_,H_);y=300+E['hy']*60
    if E['joue']:
        q=skia.Paint(AntiAlias=True,Color=_c('#ff5a4a',E['joue']),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,15))
        for x in(150,490):cv.drawOval(skia.Rect.MakeXYWH(x-46,y+84,92,50),q)
    if E['taches']:
        for x,yy in((168,392),(196,404),(150,412),(214,388),(438,392),(466,404),(490,392),(420,406)):cv.drawCircle(x,yy+y-300,5.4,_pl('#b5622e',.65))
    for s,x,o,so,sa in((-1,232-26*E['toon'],E['ouv'],E['so'],E['sa']),(1,408+26*E['toon'],E['ouv'] if E['ouvd'] is None else E['ouvd'],E['so'] if E['sod'] is None else E['sod'],E['sa'] if E['sad'] is None else E['sad'])):
        (oeil_toon if E['toon'] else oeil)(cv,x,y,s,E,o);by=y-92-so*44-12*max(0,o-1);dy=sa*26   # sa>0 : colere, <0 : inquiet
        p=skia.Path();p.moveTo(x+s*62,by-dy+8);p.quadTo(x+s*10,by-16-dy*.2,x-s*50,by+dy+4);sourcil_toon(cv,x,s,by,dy,E) if E['toon'] else sourcil_fin(cv,x,s,by,dy,E) if E['fin'] else cv.drawPath(p,_tr(E['sourc'],20 if not E['cil'] else 11))
    if E['ride']:
        for s in(-1,1):p=skia.Path();p.moveTo(320+s*96,y+110);p.quadTo(320+s*128,y+140,320+s*122,y+180);q=_tr(K,4);q.setAlphaf(E['ride']);cv.drawPath(p,q)
    if E['toon']:cv.save();cv.translate(320,470);cv.scale(.86,.86);cv.translate(-320,-462)
    bouche(cv,E,y=462+(y-300)*.6)
    if E['toon']:cv.restore()
    if E['sueur']:
        u=E['sueur']
        for x,a,b in((112,0,1.),(534,.35,.8)):
            q=(u+a)%1;yy=170+q*210;r=17*b;p=skia.Path();p.moveTo(x,yy-r*2);p.cubicTo(x+r*.5,yy-r*.8,x+r,yy-r*.2,x+r,yy+r*.3);p.arcTo(skia.Rect.MakeXYWH(x-r,yy-r*.7,2*r,2*r),0,180,False);p.cubicTo(x-r,yy-r*.2,x-r*.5,yy-r*.8,x,yy-r*2);cv.drawPath(p,_pl('#8fdcff',.95*min(1,4*(1-q))));cv.drawPath(p,_tr('#2f78a8',4));cv.drawCircle(x-r*.3,yy+r*.1,r*.24,_pl('#ffffff'))
    a=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)/255;return a[::-1].copy()
if __name__=='__main__':
    import sys,cv2
    G=[dict(),dict(bouche='sourire',so=.3),dict(ouv=.55,bouche='plat',sa=.1,so=-.2),dict(ouv=.5,ouvd=.9,bouche='coin',sod=.6),dict(ouv=1.35,pup=.45,bouche='o',so=.7,sa=-.7,sueur=.3),dict(ouv=1.35,pup=.35,bouche='cri',so=.8,sa=-.5),dict(ouv=1.1,ry=-1,bouche='vague',sa=-.9,so=.4,sueur=.5),dict(ouv=1.2,rx=1,bouche='dents',sa=-.8,so=.4),dict(ouv=0,bouche='ouvert',so=.4),
     *[dict(cil=1,sourc='#1b1420',levre='#c4213c',iris='#4a2a3a',fard='#b05a8a',joue=.25,**z) for z in(dict(ouv=.75,bouche='sourire'),dict(ouv=0,bouche='plat'),dict(ouv=.7,rx=.8,bouche='coin',so=.2))],*[dict(cil=1,sourc='#1b1420',levre='#c4213c',iris='#e0182c',joue=0,ride=.5,**z) for z in(dict(ouv=1.3,pup=.5,bouche='large',bo=1,so=.4,sa=.5),dict(ouv=.9,bouche='large',bo=.3,so=.2,sa=.3))]]
    I=[(lambda a:(a[...,:3]*a[...,3:]+(1-a[...,3:])*np.array([.96,.76,.6]))[::-1,:,::-1])(dessine(taches=i<9,**g)) for i,g in enumerate(G)];I+=[np.ones_like(I[0])]*((-len(I))%7);cv2.imwrite(sys.argv[1],(np.vstack([np.hstack(I[k:k+7]) for k in range(0,len(I),7)])[::2,::2]*255).astype('u1'))
