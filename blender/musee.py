"""Musee des legendes : galerie de 36 m, sept vitrines, baldaquin a quatre colonnes, accueil. +Y = fond. Unites : metres."""
from heros import *
import skia
def _skia(nom,l,h,f):
    p=f'{TMP}/{nom}.png'
    if not os.path.exists(p):sf=skia.Surface(l,h);f(sf.getCanvas(),l,h);sf.makeImageSnapshot().save(p,skia.kPNG)
    return p
def imgmat(p,rep=(1,1),r=.6,b=0,emit=0,coat=0):
    m=D.materials.new('img');m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;q=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');uv=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(*rep,1);t=n.new('ShaderNodeTexImage');t.image=D.images.load(p,check_existing=True);l(uv.outputs['UV'],mp.inputs[0]);l(mp.outputs[0],t.inputs[0]);l(t.outputs[0],q.inputs['Base Color']);q.inputs['Roughness'].default_value=r;q.inputs['Coat Weight'].default_value=coat
    if emit:l(t.outputs[0],q.inputs['Emission Color']);q.inputs['Emission Strength'].default_value=emit
    g=n.new('ShaderNodeGroup');g.node_tree=BR;l(q.outputs[0],g.inputs[0]);l(g.outputs[0],out.inputs[0]);return m
def pan(nom,w,h,m,p,r=(PI/2,0,0)):o=plan(nom,w,h,m,None,p,r);o.visible_shadow=True;return o
P_=visage._pl;TR=visage._tr
def damas(cv,l,h):
    cv.clear(visage._c('#d9715c'));c=P_('#e98d74');d=P_('#f0b45a',.75)
    for ox,oy in((l/2,h/2),(0,0),(l,0),(0,h),(l,h)):
        cv.save();cv.translate(ox,oy)
        for k in range(8):cv.save();cv.rotate(k*45);cv.drawOval(skia.Rect.MakeXYWH(-13,-104,26,78),c);cv.restore()
        p=skia.Path();p.moveTo(0,-150);p.cubicTo(66,-90,66,-40,0,0);p.cubicTo(-66,-40,-66,-90,0,-150);cv.drawPath(p,TR('#f0b45a',5));p=skia.Path();p.moveTo(0,150);p.cubicTo(66,90,66,40,0,0);p.cubicTo(-66,40,-66,90,0,150);cv.drawPath(p,TR('#f0b45a',5));cv.drawCircle(0,0,17,d);cv.drawCircle(0,-118,9,d);cv.drawCircle(0,118,9,d);cv.restore()
def tapis(cv,l,h):
    cv.clear(visage._c('#a51f33'));cv.drawRect(skia.Rect.MakeXYWH(14,0,l-28,h),P_('#7d1426'));cv.drawRect(skia.Rect.MakeXYWH(30,0,l-60,h),P_('#b8283c'))
    for x in(20,l-26):cv.drawRect(skia.Rect.MakeXYWH(x,0,6,h),P_('#f0b45a'))
    for x in(l*.5,l*.24,l*.76):
        for y,z in((h*.25,1),(h*.75,1)):
            cv.save();cv.translate(x,y+(h*.25 if abs(x-l/2)>9 else 0));cv.rotate(45);cv.drawRect(skia.Rect.MakeXYWH(-15,-15,30,30),P_('#f0b45a'));cv.drawRect(skia.Rect.MakeXYWH(-8,-8,16,16),P_('#7d1426'));cv.restore()
def portrait(k):
    F=[('#3f7f86','#f0c08a'),('#7a4a86','#9fc4a0'),('#c98a3a','#e8e0d0'),('#3a5a9a','#d99a7a'),('#8a3a3a','#b8c8e0'),('#4a7a4a','#f2d0a0')][k%6]
    def f(cv,l,h):
        cv.clear(visage._c(F[0]));q=P_('#ffffff',.14);cv.drawCircle(l*.5,h*.42,l*.42,q);cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(l*.16,h*.66,l*.68,h*.5),40,40),P_(['#2b2433','#7d1426','#22407a'][k%3]));cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(l*.29,h*.22,l*.42,h*.48),34,34),P_(F[1]));K=P_('#1d1216')
        n=[2,1,3,2,2,0][k%6]
        for i in range(n):x=l*(.5+(i-(n-1)/2)*.17);cv.drawOval(skia.Rect.MakeXYWH(x-19,h*.40,38,34),P_('#ffffff'));cv.drawCircle(x+3,h*.40+18,11,K)
        p=skia.Path();p.moveTo(l*.41,h*.60);p.quadTo(l*.5,h*(.56 if k%2 else .65),l*.59,h*.60);cv.drawPath(p,TR('#1d1216',7))
        if k%6==0:cv.drawRect(skia.Rect.MakeXYWH(l*.25,h*.17,l*.5,h*.06),K);cv.drawRect(skia.Rect.MakeXYWH(l*.33,h*.02,l*.34,h*.16),K)
        if k%6==1:
            for s in(-1,1):p=skia.Path();p.moveTo(l*(.5+s*.12),h*.23);p.lineTo(l*(.5+s*.24),h*.06);p.lineTo(l*(.5+s*.2),h*.26);p.close();cv.drawPath(p,P_('#e8dcc0'))
        if k%6==3:cv.drawOval(skia.Rect.MakeXYWH(l*.34,h*.54,l*.32,h*.24),P_('#efe6da'))
    return f
def verre():
    m=D.materials.new('verre');m.use_nodes=True;T=m.node_tree;n=T.nodes;out=next(q for q in n if q.type=='OUTPUT_MATERIAL');tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.98,.97,1);gl=n.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.03;fr=n.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.35;x=n.new('ShaderNodeMixShader');lp=n.new('ShaderNodeLightPath');mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';T.links.new(fr.outputs[0],mu.inputs[0]);T.links.new(lp.outputs['Is Camera Ray'],mu.inputs[1]);T.links.new(mu.outputs[0],x.inputs[0]);T.links.new(tr.outputs[0],x.inputs[1]);T.links.new(gl.outputs[0],x.inputs[2]);T.links.new(x.outputs[0],out.inputs[0]);return m
Or=lambda:mat('#e8b545',.28,'grain',1.2,.08,.12,met=1);NO=lambda:mat('#7a4526',.42,'bois',1.1,.35,.3,coat=.35);CR=lambda:mat('#fbf0de',.55,'grain',1.2,.12,.08);ME=lambda:mat('#7fb9a4',.55,'grain',1.2,.15,.1)
def colonne(b,p,h,r=.30,c=None):
    c=c or mat('#f6e9d6',.30,'enduit',.7,.05,.22,coat=.4)
    with b.pousse(p):b.box(r*3,r*3,.22,CR(),(0,0,.11));b.met(lathe([(0,.2),(r*1.4,.2),(r*1.42,.30),(r*1.2,.36),(r*1.24,.44),(r*1.04,.50),(r,.62),(r*.97,h*.5),(r*.88,h-.62),(r*.95,h-.58),(r*.90,h-.54),(r*1.05,h-.40),(r*1.45,h-.22),(r*1.45,h-.2),(0,h-.2)],40),c);b.met(cyl(r*1.12,r*1.12,.09,40,.03),Or(),(0,0,h-.60));b.met(cyl(r*1.25,r*1.25,.09,40,.03),Or(),(0,0,.40));b.box(r*3.1,r*3.1,.2,CR(),(0,0,h-.1));[b.met(sph(.10,10,(1,.7,1.2)),Or(),(r*1.25*math.cos(a),r*1.25*math.sin(a),h-.33)) for a in np.arange(8)*PI/4]
def vitrine(p,rz,num,nom,pays,voile=None,l=1.9,h=2.9,porte=False):
    """socle, cage de laiton, plaque ; verre separe. rend (racine, porte)"""
    o=vide('vit%d'%num,None,p);o.rotation_euler=(0,0,rz);b=Bati();w=l/2;z0=.62
    b.box(l+.24,l+.24,.16,NO(),(0,0,.08),b=.03);b.box(l+.06,l+.06,z0-.16,NO(),(0,0,z0/2+.05),b=.03);b.box(l+.2,l+.2,.10,Or(),(0,0,z0-.02),b=.03)
    for q in(-1,1):b.box(l*.40,.05,.30,mat('#5f3219',.45,'bois',1.1,.3,coat=.3),(q*l*.24,-w-.04,.34),b=.02)
    b.box(l-.06,l-.06,.05,mat('#24546b',.85,'toile',.8,.3,sheen=.4) if num<7 else mat('#7d1426',.8,'toile',.8,.3,sheen=.6),(0,0,z0+.05))
    for sx in(-1,1):
        for sy in(-1,1):b.box(.075,.075,h,Or(),(sx*w,sy*w,z0+h/2),b=.02);b.met(sph(.085,12),Or(),(sx*w,sy*w,z0+h+.30))
    for z,e in((z0+.05,.08),(z0+h,.09)):
        for q in(-1,1):b.box(l+.08,.08,e,Or(),(0,q*w,z),b=.02);b.box(.08,l+.08,e,Or(),(q*w,0,z),b=.02)
    b.box(l+.2,l+.2,.16,NO(),(0,0,z0+h+.12),b=.03);b.box(l+.06,l+.06,.08,Or(),(0,0,z0+h+.23),b=.02);b.box(l*.55,.09,.44,mat('#17344a',.4,'grain',1,.1,coat=.3),(0,-w-.02,z0+h+.32),b=.04);b.met(texte(str(num),.30,.05),Or(),(0,-w-.09,z0+h+.32),v=0)
    b.box(1.18,.04,.34,mat('#e8b545',.3,met=1),(0,-w-.10,.36),b=.02);T=texte(nom,.115,.012,'fira-sans-700');k=min(1,1.02/np.ptp(T[0][:,0]));b.met((T[0]*k,T[1],T[2]),mat('#2a1a10',.5),(0,-w-.125,.42),v=0);b.met(texte(pays,.075,.012,'fira-sans-700'),mat('#2a1a10',.5),(0,-w-.125,.275),v=0)
    if not voile:b.met(cyl(.16,.10,.10,20),mat('#22252c',.4,met=.5),(0,-.2,z0+h-.04));b.met(cyl(.10,.10,.02,20),lum('#ffe2ac',9),(0,-.2,z0+h-.07))
    b.fin('vit%d_m'%num,o);G=Bati();V=verre();pv=None
    if not voile:
        for a in(0,1,2):
            with G.pousse((0,0,0),(0,0,(a+1)*PI/2)):G.box(l-.06,.012,h-.06,V,(0,-w,z0+h/2),b=.002)
        g=G.fin('vit%d_v'%num,o);g.visible_shadow=False;pv=vide('porte%d'%num,o,(-w+.02,-w,0));G=Bati();G.box(l-.05,.014,h-.08,V,(l/2-.02,0,z0+h/2),b=.002);g=G.fin('porte%d_v'%num,pv);g.visible_shadow=False;B=Bati()
        for x in(.05,l-.09):B.box(.05,.05,h-.1,Or(),(x,-.02,z0+h/2),b=.015)
        for z in(z0+.10,z0+h-.09):B.box(l-.1,.05,.05,Or(),(l/2-.02,-.02,z),b=.015)
        B.met(sph(.06,12),Or(),(l-.16,-.09,z0+1.0));B.fin('porte%d_m'%num,pv)
    else:                                                               # drap de velours qui retombe
        n=72;m=46;V_=[];F=[];H=z0+h+.62
        for j in range(m):
            u=j/(m-1)
            for i in range(n):
                a=2*PI*i/n;c,s_=math.cos(a),math.sin(a);sq=1/max(abs(c),abs(s_));rr=min(sq,1.22)
                if u<.25:R_=(u/.25);z=H-.10*R_**3;rad=(w+.10)*R_*rr
                else:q=(u-.25)/.75;z=H-.10-q*(H-.42);rad=(w+.12+.10*q)*rr+(.075*q**.7)*math.sin(a*13+1.7*math.sin(a*3+num))+.03*q*math.sin(a*29)
                V_.append((rad*c,rad*s_,z+.05*math.sin(a*5+num)*(u>.9)))
        for j in range(m-1):
            for i in range(n):k=j*n+i;k2=j*n+(i+1)%n;F.append((k,k+n,k2+n,k2))
        V_=np.array(V_);F=np.array(F);b=Bati();b.met((V_,lisse(V_,F),F),mat(voile,.8,'toile',.7,.2,.12,sheen=.8),v=0)
        T=texte('?',.9,.03);b.met(T,mat('#f2c14a',.4,'toile',1,.2,met=.3),(0,-w-.30,1.9),(-.03,0,0),v=0);b.fin('voile%d'%num,o)
    return o,pv
def musee():
    X=4.6;Y0,Y1=-9.,31.;H=7.6;M={};b=Bati();dam=imgmat(_skia('damas',256,512,damas),(1,1),.75);BO=NO()
    # sol : damier poli
    A=mat('#f7ead6',.16,'enduit',.7,.03,.16,coat=.5);B=mat('#79b49f',.16,'enduit',.7,.03,.2,coat=.5);t=.92
    for i in range(10):
        for j in range(44):b.box(t-.012,t-.012,.08,[A,B][(i+j)%2],((i-4.5)*t,Y0+(j+.5)*t,-.04),b=.006,v=.05)
    b.box(10,42,.05,mat('#5a4a3a',.9),(0,11,-.09));b.fin('sol');pan('tapis',2.3,33,imgmat(_skia('tapis',256,256,tapis),(1,14.3),.92),(0,8.6,.012),(0,0,0))
    # murs lateraux perces de fenetres hautes (gauche) ; tableaux (droite et entre les fenetres)
    b=Bati();FE=[3.,9.,15.,21.];lf,z1,z2=1.5,3.05,6.35
    def murs(s):
        x=s*X;ys=[Y0]+[v for f in FE for v in(f-lf/2,f+lf/2)]+[Y1] if s<0 else [Y0,Y1]
        for k in range(0,len(ys),2):
            L=ys[k+1]-ys[k];pan('mur%d%d'%(s,k),L,H-1.35,imgmat(f'{TMP}/damas.png',(L/1.3,(H-1.35)/2.6),.75),(x,(ys[k]+ys[k+1])/2,1.35+(H-1.35)/2),(PI/2,0,-s*PI/2));b.box(.3,L,H,CR(),(x+s*.16,(ys[k]+ys[k+1])/2,H/2),v=0)
        if s<0:
            for f in FE:
                for za,zb in((1.35,z1),(z2,H)):pan('mb%d%d'%(f,za),lf,zb-za,imgmat(f'{TMP}/damas.png',(lf/1.3,(zb-za)/2.6),.75),(x,f,(za+zb)/2),(PI/2,0,PI/2));b.box(.3,lf,zb-za,CR(),(x-.16,f,(za+zb)/2),v=0)
                for q in(-1,1):b.box(.34,.16,z2-z1+.3,CR(),(x+.03,f+q*(lf/2+.06),(z1+z2)/2));b.box(.10,.07,z2-z1,CR(),(x-.1,f+q*lf*.17,(z1+z2)/2))
                for z in(z1-.08,z2+.08):b.box(.42,lf+.42,.18,CR(),(x+.05,f,z))
                for i in range(1,5):b.box(.08,lf,.055,CR(),(x-.1,f,z1+i*(z2-z1)/5))
        b.box(.10,Y1-Y0,1.35,BO,(x-s*.05,(Y0+Y1)/2,.675));b.box(.18,Y1-Y0,.10,Or(),(x-s*.08,(Y0+Y1)/2,1.38));b.box(.22,Y1-Y0,.26,CR(),(x-s*.1,(Y0+Y1)/2,.13));b.box(.5,Y1-Y0,.24,CR(),(x-s*.2,(Y0+Y1)/2,H-.12));b.box(.34,Y1-Y0,.12,Or(),(x-s*.16,(Y0+Y1)/2,H-.36))
        for i in range(int((Y1-Y0)/1.0)):b.box(.05,.74,.78,mat('#8a5230',.42,'bois',1.1,.35,.3,coat=.35),(x-s*.115,Y0+.5+i,.80),b=.02)
        for i in range(int((Y1-Y0)/.34)):b.box(.16,.15,.14,CR(),(x-s*.38,Y0+.17+i*.34,H-.32),b=.02)
        for y in(0.,6.,12.,18.,24.):b.box(.34,.62,H-.4,CR(),(x-s*.14,y,H/2-.1));b.box(.44,.78,.5,CR(),(x-s*.18,y,.25));b.box(.48,.82,.34,Or(),(x-s*.2,y,H-.62),b=.04)
        n=0
        for y in([3.,9.,15.,21.,-4.5] if s>0 else [-4.5,-2.,26.8]):
            for dz,w,h,dy in(((4.55,1.5,1.9,0),(2.35,.8,1.0,-.75),(2.35,.8,1.0,.55)) if s>0 else ((4.2,1.5,1.9,0),)):
                yy=y+dy;m=imgmat(_skia('port%d'%((n*5+(s>0)*2)%6),320,420,portrait((n*5+(s>0)*2)%6)),(1,1),.45,coat=.4);pan('tab',w,h,m,(x-s*.075,yy,dz),(PI/2,0,-s*PI/2));n+=1
                for q in(-1,1):b.box(.12,.12,h+.24,Or(),(x-s*.07,yy+q*(w/2+.05),dz),b=.04);b.box(.12,w+.24,.12,Or(),(x-s*.07,yy,dz+q*(h/2+.05)),b=.04)
                b.met(sph(.12,10,(.6,1.3,1)),Or(),(x-s*.09,yy,dz+h/2+.12))
    [murs(s) for s in(-1,1)]
    # fond : grande arche, rosace ; entree
    pan('mf',9.2,H,imgmat(f'{TMP}/damas.png',(7,H/2.6),.75),(0,Y1,H/2));b.box(9.6,.3,H,CR(),(0,Y1+.17,H/2),v=0);b.box(9.2,.1,1.35,BO,(0,Y1-.05,.675));b.box(9.2,.2,.1,Or(),(0,Y1-.1,1.38));b.box(9.2,.5,.24,CR(),(0,Y1-.25,H-.12))
    b.met(cyl(1.42,1.42,.12,56,.03),Or(),(0,Y1-.02,5.55),(PI/2,0,0));b.met(cyl(1.28,1.28,.14,56,.01),lum('#cfeaff',1.6),(0,Y1-.03,5.55),(PI/2,0,0))
    for a in range(12):b.met(tube([(0,Y1-.2,5.55),(1.3*math.cos(a*PI/6),Y1-.2,5.55+1.3*math.sin(a*PI/6))],.028,6),Or())
    for r in(.45,.9):b.met(tube([(r*math.cos(a),Y1-.2,5.55+r*math.sin(a)) for a in np.linspace(0,2*PI,41)],.03,6,False),Or())
    pan('me',9.2,H,imgmat(f'{TMP}/damas.png',(7,H/2.6),.75),(0,Y0,H/2),(PI/2,0,PI));b.box(9.6,.3,H,CR(),(0,Y0-.17,H/2),v=0);b.box(3.2,.16,4.2,CR(),(0,Y0+.05,2.1));b.box(2.6,.2,3.9,NO(),(0,Y0+.08,1.95));[b.box(1.1,.24,1.5,mat('#8a5230',.42,'bois',1.1,.35,.3,coat=.35),(q*.62,Y0+.1,z),b=.03) for q in(-1,1) for z in(.95,2.75)];[b.met(sph(.08,12),Or(),(q*.12,Y0+.28,1.9)) for q in(-1,1)]
    # banderoles
    for i,(y,c) in enumerate(((0.,'#22407a'),(6.,'#e0a93a'),(12.,'#22407a'),(18.,'#e0a93a'))):
        for s in(-1,1):
            V,N,F=tissu(.62,.03,2.1,.01,14,.02,1.4,i+s);b.met((V,N,F),mat(c,.7,'toile',.8,.2,.12,sheen=.5),(s*(X-.36),y,4.55),(0,0,PI/2),v=0);b.met(tube([(s*(X-.36),y-.40,5.62),(s*(X-.36),y+.40,5.62)],.03,8),Or());b.met(cyl(.17,.17,.03,24,.01),mat('#fbf0de',.6),(s*(X-.41),y,4.75),(0,PI/2,0),v=0);b.met(sph(.10,12,(.3,1,.62)),mat('#1d1216',.4),(s*(X-.44),y,4.75),v=0)
    # baldaquin devant la sept
    b.box(4.9,5.0,.14,CR(),(0,23.6,.07),b=.03);b.box(4.5,4.6,.10,mat('#b8283c',.9,'toile',.8,.3,sheen=.4),(0,23.6,.17),b=.03);M['col']=[(q*1.75,y) for y in(22.0,25.2) for q in(-1,1)]
    for x,y in M['col']:colonne(b,(x,y,.14),4.6,.24)
    for q in(-1,1):b.box(4.4,.5,.34,CR(),(0,23.6+q*1.6,4.9));b.box(4.5,.56,.09,Or(),(0,23.6+q*1.6,5.1));b.box(.5,3.7,.34,CR(),(q*1.75,23.6,4.9));b.box(.56,3.8,.09,Or(),(q*1.75,23.6,5.1))
    for i in range(14):b.met(sph(.09,10),Or(),(-2.1+i*.323,21.98-.28,5.22))
    # accueil
    b.box(2.6,.9,1.05,NO(),(-1.9,-5.2,.52),b=.03);b.box(2.8,1.1,.08,CR(),(-1.9,-5.2,1.09),b=.03);[b.box(.72,.05,.7,mat('#8a5230',.42,'bois',1.1,.35,.3,coat=.35),(-1.9+(k-1)*.82,-5.67+.93,.55),b=.02) for k in range(3)]
    b.met(cyl(.09,.11,.05,20),Or(),(-1.0,-5.2,1.13));b.met(sph(.13,18,(1,1,.62)),Or(),(-1.0,-5.2,1.17));b.met(cyl(.02,.02,.07,8),Or(),(-1.0,-5.2,1.24))
    b.met(tube([(-2.9,-5.2,1.13),(-2.9,-5.2,1.62)],.025,8),Or());b.met(cyl(.15,.15,.03,24),Or(),(-2.9,-5.2,1.12));b.met(lathe([(.22,0),(.20,.05),(.10,.20),(.04,.22)],28),lum('#7fe0b0',1.8),(-2.9,-5.2,1.58))
    for k in range(5):b.box(.34,.26,.05,mat(['#e23b34','#22407a','#e0a93a','#fbf0de','#4f8f6a'][k],.6),(-2.2,-5.2,1.15+k*.052),(0,0,k*.3),b=.01)
    # fauteuil dos au mur d'entree
    Fv=mat('#22407a',.75,'toile',.7,.3,.14,sheen=.6)
    with b.pousse((-1.9,-7.0,0)):b.met(tissu(1.25,1.05,.5,.14,14,.02),Fv,(0,0,.42),v=0);b.met(tissu(1.3,.34,1.9,.16,14,.02),Fv,(0,-.52,1.05),(.08,0,0),v=0);[b.met(tissu(.24,1.0,.5,.11,10,.01),Fv,(q*.62,.05,.78),v=0) for q in(-1,1)];b.met(tube(courbe((-.66,-.46,1.7),(0,-.44,2.12),(.66,-.46,1.7)),.05,8),Or(),v=0);[b.met(cyl(.05,.03,.2,10),Or(),(q*.5,w*.4,.0)) for q in(-1,1) for w in(-1,1)]
    # cordons de velours
    PO=[(s*1.62,y) for s in(-1,1) for y in(3.6,8.4,9.6,14.4,15.6,20.2)]
    for x,y in PO:b.met(lathe([(0,0),(.17,0),(.17,.03),(.05,.07),(.03,.12),(.028,.86),(.05,.88),(.03,.92),(.06,.96),(.05,1.03),(0,1.06)],20),Or(),(x,y,0))
    for s in(-1,1):
        for a,c in((3.6,8.4),(9.6,14.4),(15.6,20.2)):b.met(tube(courbe((s*1.62,a,.9),(s*1.62,(a+c)/2,.52),(s*1.62,c,.9)),.045,10),mat('#b8283c',.8,'toile',2,.4,sheen=.8),v=0)
    b.fin('decor')
    # plafond : laisse entrer la lumiere d'ambiance, visible seulement par la camera et les reflets
    b=Bati();b.box(9.4,Y1-Y0,.1,mat('#fbeedd',.8,'enduit',.7,.2,.08),(0,(Y0+Y1)/2,H+.06),v=0)
    for i in range(14):b.box(9.2,.30,.34,CR(),(0,Y0+1.5+i*3,H-.12));b.box(9.2,.36,.06,Or(),(0,Y0+1.5+i*3,H-.30))
    for x in(-1.5,1.5):b.box(.30,Y1-Y0,.30,CR(),(x,(Y0+Y1)/2,H-.10))
    for i in range(13):b.box(2.6,2.4,.05,lum('#dff2ff',1.3),(0,Y0+3+i*3,H-.02))
    o=b.fin('plafond');o.visible_shadow=o.visible_diffuse=False
    # lustres
    M['lustres']=[];b=Bati();b.met(tube([(0,0,0),(0,0,1.5)],.022,8),Or());b.met(lathe([(0,-.62),(.05,-.58),(.10,-.48),(.04,-.36),(.13,-.2),(.16,-.08),(.06,.06),(.04,.2)],24),Or())
    for k in range(8):
        a=k*PI/4;c,s_=math.cos(a),math.sin(a);b.met(tube(courbe((.08*c,.08*s_,-.12),(.42*c,.42*s_,-.36),(.78*c,.78*s_,-.02)),.026,8),Or());b.met(cyl(.10,.07,.05,16),Or(),(.78*c,.78*s_,-.03));b.met(cyl(.03,.03,.16,10),CR(),(.78*c,.78*s_,.02));b.met(sph(.055,12,(1,1,1.7)),lum('#ffd48a',16),(.78*c,.78*s_,.25))
        for j in range(4):b.met(sph(.035,8,(1,1,1.5)),mat('#dff2ff',.05,coat=1,spec=.9,emit=.15),(.42*math.cos(a+.39)*(1+.1*j),.42*math.sin(a+.39)*(1+.1*j),-.30+.06*j-.10*(j%2)))
    l0=b.fin('lustre')
    for i,y in enumerate((-4.5,4.5,10.5,16.5)):o=l0 if not i else instance(l0,(0,0,0));o.location=(0,y,H-1.75);M['lustres'].append(o)
    # vitrines
    M['v']={};M['porte']={}
    for n,(p,r,nom,pays,vo) in {1:((-3.0,6,0),.0,'KAPPA','JAPON',None),2:((3.0,6,0),.0,'NØKKEN','NORVÈGE',None),3:((-3.0,12,0),0,'DRAUGR','ISLANDE',None),4:((3.0,12,0),0,'?','?','#7d1a4a'),5:((-3.0,18,0),0,'?','?','#22407a'),6:((3.0,18,0),0,'?','?','#8a5a1a')}.items():
        s=1 if p[0]<0 else -1;M['v'][n],M['porte'][n]=vitrine(p,s*PI/2,n,nom,pays,vo)
    M['v'][7],M['porte'][7]=vitrine((0,28.6,0),0,7,'ROKUROKUBI','JAPON',None,2.2,3.2);return M
JOUR=dict(ciel=['#fff1dc','#e9e6f2','#b9d6f5','#7fb2ea'],sol=((-.80,-.16,.58),'#ffe0ae',7.5,1.0),halo=('#fff3d0',0,0),brume=('#ffdcb8',16,.7,.45),amb=.95,expo=.12,lampes=1)
NUIT=dict(ciel=['#3b5a63','#2b464f','#1b323b','#0f2028'],sol=((-.78,-.20,.62),'#9fd6dc',2.3,1.2),halo=('#fff',0,0),brume=('#16282d',7,3.4,.93),amb=.34,expo=.45,lampes=.0)
if __name__=='__main__':
    M=musee();moteur(360,640,8,False);Q=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(4)
    for n,(L,p,c,f) in enumerate(((JOUR,(0,-1.2,1.7),(0,20,2.5),58),(NUIT,(0,-1.2,1.7),(0,20,2.5),58),(JOUR,(1.0,3.4,1.5),(-3.0,6.6,2.0),58),(JOUR,(0,17.2,1.6),(0,28,2.9),54))):
        if n not in Q:continue
        lumiere(L);cadre(p,c,f,f=11);S.render.filepath=f'{sys.argv[1]}_{n}.png';bpy.ops.render.render(write_still=True)
