"""L'immeuble miniature : paliers (un par voisin), escalier, cuisine de Mamie, facade sous la neige. Chaque lieu est un groupe que l'on montre ou cache.
Reperes : PAL(n) palier n (mur en y=0, porte en x=0) ; CUI cuisine (porte sur le mur de gauche) ; FAC facade."""
from poupees import *
def papier(c1,c2,mot):
    """papier peint a motif, dessine une fois"""
    import skia,visage
    nom=f'papier_{mot}_{c1[1:]}';p=f'{TMP}/{nom}.png'
    if not os.path.exists(p):
        sf=skia.Surface(512,512);cv=sf.getCanvas();cv.clear(visage._c(c1));q=visage._pl(c2);t=visage._tr(c2,7)
        for i in range(-1,5):
            for j in range(-1,5):
                x,y=i*128+(j%2)*64+32,j*128+32
                if mot=='feuille':
                    for a in(-38,38):cv.save();cv.translate(x,y);cv.rotate(a);cv.drawOval(skia.Rect.MakeXYWH(-11,-46,22,46),q);cv.restore()
                    cv.drawLine(x,y-10,x,y+36,t)
                elif mot=='rond':cv.drawCircle(x,y,17,q);cv.drawCircle(x+64,y,6,q)
                elif mot=='losange':cv.save();cv.translate(x,y);cv.rotate(45);cv.drawRect(skia.Rect.MakeXYWH(-17,-17,34,34),q);cv.restore()
                else:cv.drawRect(skia.Rect.MakeXYWH(x-20,-10,40,540),q)
        sf.makeImageSnapshot().save(p,skia.kPNG)
    m=D.materials.new(nom);m.use_nodes=True;T=m.node_tree;n=T.nodes;l=T.links.new;b=next(q for q in n if q.type=='BSDF_PRINCIPLED');out=next(q for q in n if q.type=='OUTPUT_MATERIAL');b.inputs['Roughness'].default_value=.9;co=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.15,)*3;l(co.outputs['Object'],mp.inputs[0]);i=n.new('ShaderNodeTexImage');i.image=D.images.load(p);i.projection='BOX';l(mp.outputs[0],i.inputs[0]);g=n.new('ShaderNodeTexImage');g.image=TEX['grain'][0]();g.projection='BOX';mp2=n.new('ShaderNodeMapping');mp2.inputs['Scale'].default_value=(.8,)*3;l(co.outputs['Object'],mp2.inputs[0]);l(mp2.outputs[0],g.inputs[0]);h=n.new('ShaderNodeHueSaturation');r=n.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=.72;r.inputs['To Max'].default_value=1.12;l(g.outputs[0],r.inputs[0]);l(r.outputs[0],h.inputs['Value']);l(i.outputs[0],h.inputs['Color']);l(h.outputs[0],b.inputs['Base Color']);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=.25;u.inputs['Distance'].default_value=.02;l(g.outputs[0],u.inputs['Height']);l(u.outputs[0],b.inputs['Normal']);k=n.new('ShaderNodeGroup');k.node_tree=BR;l(b.outputs[0],k.inputs[0]);l(k.outputs[0],out.inputs[0]);return m
Bo=lambda c='#7a4a2c':mat(c,.45,'bois',1.4,.4,.3,coat=.25);La=lambda:mat('#e3ac4a',.25,met=1)
G={}
def groupe(nom,*o):G.setdefault(nom,[]).extend(x for x in o if x)
def montre(*noms):
    for n,L in G.items():
        for o in L:voir(o,n in noms)
def feuille_porte(nom,c,num,p,rz=0,dedans=False):
    """porte montee sur ses gonds : origine au gond, battant vers +x, face vers -y"""
    v=vide(nom,None,p);v.rotation_euler=(0,0,rz);g=vide(nom+'g',v);m=mat(c,.5,'bois',1.1,.25,.2,coat=.3);b=Bati();b.box(.94,.055,2.02,m,(.47,0,1.02),b=.012,v=0)
    for q in(-1,1):
        for z,h in((1.48,.72),(.50,.60)):
            for x in(.27,.67):b.box(.30,.02,h,m,(x,q*.030,z),b=.012,v=.03);b.box(.22,.02,h-.08,m,(x,q*.038,z),b=.012,v=.03)
    for q in(-1,1):b.met(sph(.038,16),La(),(.85,q*.085,1.0),v=0);b.met(cyl(.012,.012,.07,10,.002),La(),(.85,q*.03,1.0),(-q*PI/2,0,0),v=0);b.met(cyl(.034,.034,.012,18,.003),La(),(.85,q*.028,1.0),(-q*PI/2,0,0),v=0)
    b.met(tube([(.47+.020*math.cos(a),-.045,1.66+.020*math.sin(a)) for a in np.linspace(0,2*PI,17)],.006,6,False),La(),v=0);b.met(sph(.016,10),mat('#0c0c10',.1,coat=1),(.47,-.036,1.66),v=0)
    if num and not dedans:b.met(texte(num,.17,.02,'fira-sans-700'),La(),(.47,-.05,1.83),v=0)
    b.box(.24,.02,.05,La(),(.47,-.036,.92),b=.006);b.fin(nom+'_f',g);return v,g
def cadre_porte(b,x,m,y=0):
    for q in(-1,1):b.box(.11,.16,2.14,m,(x+q*.535,y-.03,1.07),b=.015)
    b.box(1.24,.18,.13,m,(x,y-.03,2.12),b=.015)
def paillasson(b,p,c='#b98a4e',mot='PAS ICI'):
    m=feutre(c,.3,8);b.met(tissu(.80,.46,.03,.012,12,.004,5),m,(p[0],p[1],p[2]+.018),v=0)
    if mot:g=texte(mot,.15,.012,'fira-sans-700');b.met((g[0]@rot(-PI/2).T,g[1]@rot(-PI/2).T,g[2]),feutre('#4a2f1c'),(p[0],p[1]-.0,p[2]+.040),v=0)
    R=random.Random(1)
    for q in(-1,1):
        for k in range(16):b.met(tube([(p[0]+q*.39,p[1]-.21+k*.028,p[2]+.02),(p[0]+q*.45,p[1]-.21+k*.028+R.uniform(-.01,.01),p[2]+.008)],.006,5),m)
def applique(b,x,z,y=0):b.met(cyl(.05,.05,.02,16,.004),La(),(x,y-.01,z),(PI/2,0,0),v=0);b.met(tube(courbe((x,y-.02,z),(x,y-.14,z-.03),(x,y-.15,z+.05),n=6),.011,8),La(),v=0);b.met(lathe([(.035,0),(.075,.03),(.10,.12),(.095,.125),(.06,.04)],24),lum('#ffcf8a',3.2),(x,y-.15,z+.05),v=0)
def sol(b,x0,x1,y0,y1,c1,c2,t=.32):
    for i in range(int(math.ceil((x1-x0)/t))):
        for j in range(int(math.ceil((y1-y0)/t))):b.met(boite(t-.008,t-.008,.04,.006,1),mat(c1 if (i+j)%2 else c2,.35,'grain',1.6,.2,.14,coat=.3),(x0+(i+.5)*t,y0+(j+.5)*t,-.02),v=.10)
PX=lambda n:{'3':0,'8':12,'12':24,'9':36,'14':48,'5':60}[n]
PCO={'5':('#2f6460','#3b7a73','losange','#24403f','#7a2c34'),'3':('#2f6460','#3b7a73','feuille','#24403f','#7a2c34'),'8':('#8c4a50','#a05c5e','rond','#4d262b','#2f5f86'),'12':('#b98534','#c99a4a','losange','#5b3a1c','#2f5a4a'),'9':('#4d4a7c','#5f5b92','raye','#2c2948','#d98a2e'),'14':('#3a5f86','#4a719a','feuille','#22384f','#c9553a')}
PORTES={}
def palier(n):
    X=PX(n);c1,c2,mo,ci,cp=PCO[n];b=Bati();b.pousse((X,0,0));P=papier(c1,c2,mo);W=Bo(ci)
    g=3. if n=='3' else 0.;[b.box(w,.12,h,P,(x,.09,z),v=0) for x,w,z,h in((-1.79-g/2,2.6+g,1.06,2.12),(1.79,2.6,1.06,2.12),(-g/2,6.18+g,3.62,3.0))]
    for x,w in((-1.86,2.44),(1.86,2.44)):
        b.box(w,.05,.88,W,(x,.02,.44),b=.01);b.box(w,.09,.05,W,(x,.0,.90),b=.012);b.box(w,.08,.13,W,(x,.0,.065),b=.012)
        for k in range(5):b.box(w/5-.10,.03,.56,W,(x-w/2+(k+.5)*w/5,-.01,.50),b=.012,v=.10)
    if n!='3':b.box(6.2,.10,.10,W,(0,.0,3.05),b=.02)
    cadre_porte(b,0,W);sol(b,-3.1,3.1,-3.0,.05,'#d9cbb0',c1 if n!='12' else '#8a4a2a');paillasson(b,(0,-.36,0));applique(b,1.02,1.78,.03);applique(b,-1.02,1.78,.03)
    # tableau, plante, parapluies : un detail par etage
    b.box(.46,.03,.58,La(),(1.75,.0,1.78),b=.01);b.box(.38,.035,.50,mat({'5':'#c9a07a','3':'#7fa3a0','8':'#5ec3d6','12':'#d8c08a','9':'#e8a05a','14':'#e6e0d2'}[n],.7),(1.75,-.004,1.78),b=.005)
    F=mat('#2c2a33',.6);b.met(sph(.10,16,(1,.12,1.2)),F,(1.75,-.02,1.82),v=0);b.met(sph(.17,16,(1,.08,.7)),F,(1.75,-.02,1.62),v=0)
    b.met(lathe([(0,0),(.13,0),(.17,.30),(.19,.32),(.16,.33),(0,.30)],24),mat('#a8542f',.7,'grain',1.5,.4,.2),(-1.72,-.26,0),v=0);R=random.Random(X+3)
    for k in range(16):a=R.uniform(0,2*PI);r=R.uniform(.10,.34);h=R.uniform(.35,.80);b.met(tube(courbe((-1.72,-.26,.30),(-1.72+.4*r*math.cos(a),-.26+.4*r*math.sin(a),.30+h),(-1.72+r*math.cos(a),-.26+r*math.sin(a),.32+h*.78),n=6),np.interp(np.linspace(0,1,13),[0,.2,.6,1],[.008,.012,.034,.004]),6),feutre('#3f7a4a',.3),v=.2)
    o=b.fin('pal'+n);v,g=feuille_porte('pp'+n,cp,n,(X-.47,.03,0));PORTES[n]=g;b=Bati();Q=mat({'12':'#6a4a2a','8':'#5a2f34','9':'#3a3360'}.get(n,'#4a3a34'),.95,'enduit');b.box(5.6,.05,4.8,Q,(X,1.9,2.3));[b.box(.05,1.8,4.8,Q,(X+q*1.5,1.0,2.3)) for q in(-1,1)];b.box(3.0,1.8,.04,Bo('#5a3a24'),(X,1.0,-.02));z=b.fin('fond'+n);groupe('p'+n,o,v,z)
    if n=='14':b=Bati();b.box(9,.1,6,papier(*PCO['14'][:3]),(X,-3.0,3));b.box(9,.12,.9,W,(X,-2.98,.45));groupe('dos',b.fin('dos'))
def escalier():
    """volee contre le mur, au palier 3 : descend vers la droite"""
    b=Bati();rp=Bati();W=Bo('#24403f');T=Bo('#8a5a34');ta=feutre('#a5394a',.4)
    for k in range(11):
        x=-1.0-.27*k;z=.17*(k+1);b.box(.30,1.15,.05,T,(x,-.62,z-.025),b=.012);b.box(.03,1.13,.17,W,(x+.135,-.62,z-.11),b=.006);b.box(.302,.62,.012,ta,(x,-.62,z+.004),b=.005,v=0);b.box(.012,.62,.17,ta,(x+.155,-.62,z-.09),b=.005,v=0)
        rp.met(tube([(x,-1.16,z),(x,-1.16,z+.78)],.018,8),mat('#1c2b2b',.4,met=.6),v=0)
    rp.met(tube([(-.86,-1.16,.98),(-1.0-.27*10.6,-1.16,.98+.17*10.1)],.035,10),T,v=0);rp.box(.11,.11,1.12,T,(-.80,-1.16,.56),b=.02);rp.met(sph(.075,16),La(),(-.80,-1.16,1.18),v=0);o=b.fin('esc');groupe('rampe',rp.fin('rampe'))
    groupe('esc',o)
CY=40.;TC=(.45,CY+1.55)                                                       # cuisine : porte en x=-2.2 (mur gauche), table au centre droit
def chaise(nom,c='#c98f4a'):
    v=vide(nom);b=Bati();m=Bo(c);b.box(.40,.38,.035,m,(0,0,.44),b=.012)
    for x in(-.17,.17):
        for y in(-.16,.16):b.met(tube([(x,y,.44),(x*1.12,y*1.12,0)],[.018,.014],8),m)
        b.met(tube([(x,.17,.44),(x*1.02,.23,.96)],.018,8),m)
    for z in(.64,.78,.92):b.met(tube(courbe((-.175,.17+(z-.44)*.115,z),(0,.21+(z-.44)*.115,z),(.175,.17+(z-.44)*.115,z),n=5),.017,8),m)
    b.fin(nom+'_g',v);return v
def tasse(nom,c):
    v=vide(nom);b=Bati();m=mat(c,.25,'grain',3.,.15,.08,coat=.7);b.met(lathe([(0,.0),(.040,.0),(.046,.01),(.056,.085),(.056,.092),(.050,.090),(.044,.02),(0,.015)],28),m,v=0);b.met(tube(courbe((.052,0,.074),(.088,0,.066),(.082,0,.030),(.048,0,.022),n=6),.0075,8),m,v=0);b.met(cyl(.050,.050,.004,24,.001),mat('#5a2f1c',.15,coat=.6),(0,0,.072),v=0);b.met(lathe([(0,0),(.075,.004),(.088,.012),(.084,.016),(0,.008)],28),m,(0,0,-.012),v=0);b.fin(nom+'_g',v);return v
def ciel_f(c=None,f=None):
    m=D.materials.get('ciel_f')
    if not m:m=D.materials.new('ciel_f');m.use_nodes=True;T=m.node_tree;e=T.nodes.new('ShaderNodeEmission');e.name='e';T.links.new(e.outputs[0],next(q for q in T.nodes if q.type=='OUTPUT_MATERIAL').inputs[0])
    if c:e=m.node_tree.nodes['e'];e.inputs[0].default_value=(*lin(c),1);e.inputs[1].default_value=f
    return m
def cuisine():
    b=Bati();b.pousse((0,CY,0));P=papier('#e0a869','#eab97e','rond');W=Bo('#f0dfc0');Bl=mat('#6fa39a',.5,'bois',1.2,.25,.2,coat=.25);sol(b,-2.3,2.6,-1.6,3.1,'#f0e0c4','#c9694a',.30)
    b.box(5.0,.12,5.0,P,(.15,3.06,2.5),v=0);b.box(.12,2.2,5.0,P,(2.56,2.0,2.5),v=0);C_=papier(*PCO['5'][:3]);b.box(.12,5,5,C_,(-3.95,1.1,2.5),v=0);b.box(1.7,5,.05,Bo('#24403f'),(-3.1,1.1,-.03));b.box(1.7,.12,5,C_,(-3.1,3.2,2.5),v=0)
    for y,w,z,h in((.02,1.14,1.06,2.12),(2.32,1.36,1.06,2.12),(1.23,3.56,3.56,2.88)):b.box(.12,w,h,P,(-2.26,y,z),v=0)
    b.box(5.0,.07,.14,W,(.15,2.98,.07));b.box(.07,.66,.14,W,(-2.18,2.55,.07));b.box(.07,.9,.14,W,(-2.18,.12,.07))
    with b.pousse((-2.2,1.115,0),(0,0,PI/2)):cadre_porte(b,0,W)
    # fenetre sur la neige, au fond a droite
    b.box(1.20,.10,1.30,W,(1.55,2.98,1.66),b=.02);b.box(1.02,.02,1.12,ciel_f(),(1.55,2.925,1.66),b=.005,v=0);b.box(.05,.05,1.14,W,(1.55,2.90,1.66));b.box(1.04,.05,.05,W,(1.55,2.90,1.72));b.box(1.30,.24,.05,W,(1.55,2.90,1.02),b=.015)
    for q in(-1,1):
        V,N,F=tissu(.42,.07,1.52,.03,20,.0);V=V+np.stack([0*V[:,0],.030*np.sin(V[:,0]*44),0*V[:,0]],1);b.met((V,lisse(V,F),F),feutre('#c4505a',.4),(1.55+q*.66,2.84,1.66),v=0)
    b.met(tube([(.72,2.84,2.44),(2.38,2.84,2.44)],.018,8),La(),v=0)
    # meuble, cuisiniere, etagere
    b.box(1.9,.62,.86,Bl,(-1.0,2.66,.43),b=.02);b.box(1.96,.68,.05,Bo('#9a6236'),(-1.0,2.65,.885),b=.015)
    for x in(-1.66,-1.0):b.box(.56,.03,.66,Bl,(x,2.34,.42),b=.015,v=.06);b.met(sph(.022,10),La(),(x+.18,2.31,.60),v=0)
    b.box(.60,.05,.64,mat('#f4ead6',.35,coat=.5),(-.36,2.33,.44),b=.02);b.box(.42,.03,.26,mat('#1b1418',.2,coat=.6),(-.36,2.30,.40),b=.01);b.met(tube([(-.58,2.27,.68),(-.14,2.27,.68)],.012,8),La(),v=0)
    for z in(1.52,1.86):b.box(1.7,.24,.04,Bo('#9a6236'),(-1.0,2.90,z),b=.01)
    R=random.Random(2)
    for z in(1.54,1.88):
        x=-1.75
        while x<-.28:
            r=R.uniform(.045,.075);h=R.uniform(.09,.20);c=R.choice(['#e4553f','#f3c14b','#6fa39a','#f4ead6','#8a5fa6','#4f7fae']);b.met(lathe([(0,0),(r*.9,0),(r,.02),(r,h*.8),(r*.8,h),(0,h)],18),mat(c,.35,'grain',2,.2,.1,coat=.4),(x,2.88,z),v=.08);b.met(cyl(r*.75,r*.7,.025,14,.005),Bo('#b98a4e'),(x,2.88,z+h),v=0);x+=r*2+R.uniform(.02,.07)
    # horloge, cadres, guirlande de papier
    b.met(cyl(.19,.19,.05,36,.012),W,(.42,3.0,2.10),(PI/2,0,0),v=0);b.met(cyl(.155,.155,.01,36,.002),mat('#fffaf0',.5),(.42,2.955,2.10),(PI/2,0,0),v=0)
    for a,l,r in((.9,.085,.008),(2.6,.125,.006)):b.met(tube([(.42,2.94,2.10),(.42+l*math.sin(a),2.94,2.10+l*math.cos(a))],r,6),mat('#2a1c18',.5),v=0)
    for y,z,w,h,c in((1.5,1.75,.36,.46,'#8fb8c9'),(2.05,1.62,.28,.34,'#e8b7a0'),(2.1,2.05,.24,.24,'#c9d49a')):b.box(.03,w,h,La(),(2.48,y,z),b=.008);b.box(.035,w-.07,h-.07,mat(c,.7),(2.476,y,z),b=.004);b.met(sph(.05,12,(.2,1,1.1)),mat('#5a3a2a',.8),(2.458,y,z+.02),v=0);b.met(sph(.08,12,(.12,1,.6)),mat('#7a4a6a',.8),(2.458,y,z-.10),v=0)
    b.met(tissu(2.9,2.1,.02,.01,24,.003,4),feutre('#b8505e',.5),(TC[0],TC[1]-CY,.012),v=0)
    # table ronde et nappe
    x,y=TC[0],TC[1]-CY;b.met(tube([(x,y,.05),(x,y,.62)],[.06,.045],14),Bo(),v=0);b.met(cyl(.24,.10,.06,28,.02),Bo(),(x,y,.0),v=0);t=np.linspace(0,2*PI,73)
    V,N,F=lathe([(0,.655),(.30,.655),(.55,.654),(.585,.640),(.60,.58),(.615,.44)],72);a=np.arctan2(V[:,1],V[:,0]);k=np.clip((.64-V[:,2])/.2,0,1);V=V*np.stack([1+.05*k*np.sin(a*11),1+.05*k*np.sin(a*11),1+0*k],1);b.met((V,lisse(V,F),F),mat('#f4ead6',.9,'toile',2.4,.4,.12,sheen=.4),(x,y,0),v=0)
    for k in range(44):a=2*PI*k/44;b.met(sph(.017,8),feutre('#c4505a'),(x+.625*math.cos(a),y+.625*math.sin(a),.435),v=0)
    # suspension
    b.met(tube([(x,y,4.6),(x,y,2.05)],.008,6),mat('#2a1c18',.6),v=0);b.met(lathe([(.03,.30),(.06,.27),(.20,.10),(.27,.0),(.262,.0),(.19,.095),(.05,.25)],36),mat('#e4553f',.35,coat=.6),(x,y,1.76),v=0);b.met(sph(.055,14),lum('#ffe0a6',7),(x,y,1.80),v=0)
    # fauteuil pres de la fenetre
    f=mat('#4f7a6a',.95,'toile',2.2,.5,.2,sheen=.7);x,y=1.72,2.10
    with b.pousse((x,y,0),(0,0,-.45),1.):
        b.met(tissu(.74,.68,.26,.09,14,.012,3),f,(0,0,.26),v=0);b.met(tissu(.54,.52,.15,.06,14,.010,3,2),f,(0,-.06,.44),v=0,c=1.1);b.met(tissu(.74,.20,.80,.09,14,.014,3,4),f,(0,.28,.66),(-.14,0,0),v=0)
        for q in(-1,1):b.met(tissu(.17,.66,.42,.08,12,.010,3,5),f,(q*.33,-.02,.44),v=0);b.met(cyl(.030,.02,.13,10,.004),Bo(),(q*.28,-.24,.0),v=0)
    o=b.fin('cuisine');v,g=feuille_porte('pc','#7a2c34','5',(-2.2,CY+1.115-.47,0),PI/2,True);PORTES['c']=g;groupe('c',o,v)
    OB={};OB['ch0']=chaise('ch0');OB['ch1']=chaise('ch1','#a8542f');OB['ch2']=chaise('ch2','#6fa39a')
    for k,c in enumerate(('#e4553f','#8a5fa6','#9fc4bd')):OB['ta%d'%k]=tasse('ta%d'%k,c)
    v=OB['bou']=vide('bou');b=Bati();m=mat('#4f7fae',.25,coat=.8);b.met(lathe([(0,0),(.095,0),(.115,.03),(.105,.10),(.06,.15),(.03,.16),(0,.162)],30),m,v=0);b.met(sph(.016,10),Bo(),(0,0,.175),v=0);b.met(tube(courbe((.09,0,.05),(.15,0,.08),(.175,0,.135),n=6),np.linspace(.022,.012,13),8),m,v=0);b.met(tube(courbe((-.08,0,.13),(-.05,0,.25),(.05,0,.25),(.08,0,.13),n=6),.009,8),Bo(),v=0);b.fin('bou_g',v)
    v=OB['cha']=vide('cha');b=Bati();V,N,F=tissu(.56,.05,.40,.02,24,.018,3);V=V+np.stack([0*V[:,0],-.10*np.clip(V[:,2]*2,0,1)**2*0,0*V[:,0]],1);V[:,1]+=.55*np.clip(V[:,2]-.06,0,1)**1.1-.9*np.clip(-V[:,2]-.02,0,1)**2+.010*np.sin(V[:,0]*30);b.met((V,lisse(V,F),F),laine('#f3e2b8',4),v=0)
    for k in range(20):b.met(tube([(-.27+k*.0284,0,-.19),(-.27+k*.0284,-.01,-.29)],.006,5),laine('#e9d8b4',4))
    b.fin('cha_g',v)
    v=OB['cou']=vide('cou');b=Bati()
    for i in range(6):
        for j in range(5):b.met(tissu(.125,.125,.026,.012,5,.003,6,i+j),laine(['#e4553f','#f3c14b','#6fa39a','#8a5fa6','#f4ead6'][(i*2+j)%5],5),(-.31+i*.125,-.25+j*.125,.0),v=.05)
    b.fin('cou_g',v)
    v=OB['poi']=vide('poi');b=Bati();b.met(lathe([(.03,0),(.10,.005),(.155,.07),(.165,.14),(.135,.21),(.125,.225),(.145,.232)],36),verre_(),v=0);b.met(lathe([(0,.012),(.095,.012),(.148,.07),(.155,.14),(.143,.175),(0,.176)],36),verre_('eau_b',(.80,.93,.97,1)),v=0);[b.met(sph(.012,8),mat(['#e4553f','#f3c14b','#f4ead6'][k%3],.6),(.09*math.cos(k*2.4)*(k%5)/5,.09*math.sin(k*2.4)*(k%5)/5,.022)) for k in range(26)];b.fin('poi_g',v)
    v=OB['fis']=vide('fis');b=Bati();m=mat('#f0702a',.35,'grain',6,.3,.2,coat=.6);b.met(sph(.040,18,(1.35,.62,.95)),m,v=0);b.met(prisme([(0,-.006),(.050,-.034),(.040,0),(.050,.034),(0,.006)],.010,.003),m,(.045,.005,0),(PI/2,0,0),v=0);b.met(prisme([(-.02,0),(.022,0),(.012,.026)],.008,.002),m,(0,.004,.033),(PI/2,0,0),v=0)
    for q in(-1,1):b.met(sph(.0125,12),BL(),(-.033,q*.018,.010),v=0);b.met(sph(.0075,10),mat('#0a0709',.1,coat=1),(-.037,q*.027,.010),v=0)
    b.fin('fis_g',v)
    v=OB['tel']=vide('tel');b=Bati();m=mat('#c4323a',.3,coat=.6);b.met(tube(courbe((0,0,.09),(.025,0,.0),(0,0,-.09),n=6),.017,10),m,v=0);[b.met(sph(.032,14,(1.1,1,.75)),m,(-.010,0,q*.095),v=0) for q in(-1,1)];b.fin('tel_g',v)
    v=OB['pla']=vide('pla');b=Bati();b.box(.44,.28,.02,Bo('#9a6236'),(0,0,0),b=.008);[b.box(.44 if a else .018,.018 if a else .28,.035,Bo('#9a6236'),(0 if a else q*.21,q*.135 if a else 0,.018),b=.006) for a in(0,1) for q in(-1,1)];b.fin('pla_g',v)
    v=OB['lan']=vide('lan');b=Bati();b.met(cyl(.30,.34,.012,40,.004),verre_('flaque',(.62,.84,.90,1)),v=0);b.fin('lan_g',v)
    return OB
def verre_(nom='verre_b',c=(.95,.99,1,1)):
    m=D.materials.get(nom)
    if m:return m
    m=D.materials.new(nom);m.use_nodes=True;T=m.node_tree;n=T.nodes;out=next(q for q in n if q.type=='OUTPUT_MATERIAL');a=n.new('ShaderNodeBsdfTransparent');a.inputs[0].default_value=c;g=n.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.03;f=n.new('ShaderNodeLayerWeight');f.inputs[0].default_value=.10;x=n.new('ShaderNodeMixShader');T.links.new(f.outputs['Facing'],x.inputs[0]);T.links.new(a.outputs[0],x.inputs[1]);T.links.new(g.outputs[0],x.inputs[2]);T.links.new(x.outputs[0],out.inputs[0]);return m
FY=-60.;FEN={}
class Neige:
    def __init__(s,n=700):
        s.n=n;R=np.random.default_rng(1);s.p=R.random((n,3));s.r=R.uniform(.010,.028,n);o=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float);s.o8=o;f=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)];s.me=D.meshes.new('neige');s.me.from_pydata([(0,0,0)]*(6*n),[],[tuple(i*6+k for k in t) for i in range(n) for t in f]);s.me.polygons.foreach_set('use_smooth',np.ones(8*n,bool));s.me.materials.append(lum('#eaf2ff',.75,True));s.ob=D.objects.new('neige',s.me);COL.objects.link(s.ob);s.ob.visible_shadow=False
    def met(s,t,c,e):
        c,e=np.array(c,float),np.array(e,float);q=s.p*e;v=.35+20*s.r;q[:,2]=(q[:,2]-t*v)%e[2];q[:,0]=(q[:,0]+.25*np.sin(t*.8+s.p[:,1]*40)+t*.12)%e[0];P=q-e/2+c;s.me.vertices.foreach_set('co',(P[:,None]+s.o8[None]*s.r[:,None,None]).astype(np.float32).ravel());s.me.update()
def facade():
    b=Bati();b.pousse((0,FY,0));M_=mat('#7c4a45',.85,'brique',.35,.6,.35);P=mat('#e6d8c2',.8,'grain',1.2,.3,.15);T=mat('#3a4452',.7,'grain',1.,.5,.2);Ne=mat('#eaf1fb',.7,'grain',1.5,.4,.05,sss=.1);NI,H,L=7,1.55,6.4
    b.box(L,3.0,NI*H+.9,M_,(0,1.5,(NI*H+.9)/2),v=0)
    for e in range(NI):
        z=1.0+e*H;b.box(L+.12,.14,.08,P,(0,-.02,z-.50),b=.015)
        for k,x in enumerate((-2.25,-.75,.75,2.25)):
            if e==0 and k in(1,2):continue
            b.box(.86,.12,1.06,P,(x,-.02,z+.12),b=.02);b.box(1.0,.24,.07,P,(x,-.08,z-.44),b=.02);b.met(sculpte([D3(sph(.1,10,(4.6,1,.40)),(x,-.09,z-.395))],.02,2) if 0 else tissu(.96,.20,.05,.024,8,.008,4,e*4+k),Ne,(x,-.09,z-.385),v=0)
            for on in(0,1):
                w=vide('fe%d%d%d'%(e,k,on));B=Bati();B.pousse((x,FY-.07,z+.12));B.box(.68,.02,.88,lum(['#ffc46e','#ffb45a','#ffd592'][(e+k)%3],2.0,True) if on else mat('#1a2740',.08,coat=1),(0,0,0),b=.004,v=0);B.box(.04,.03,.88,P,(0,-.02,0),b=.005);B.box(.68,.03,.04,P,(0,-.02,.10),b=.005)
                if on:
                    c=feutre(['#c4505a','#6fa39a','#e8a050','#8a5fa6'][(e*3+k)%4],.3)
                    for q in(-1,1):B.box(.13,.02,.86,c,(q*.27,-.013,0),b=.004)
                B.fin('fe',w);groupe('f',w);FEN[(e,k,on)]=w
    z=NI*H+.9;b.box(L+.4,3.3,.16,P,(0,1.5,z),b=.03);b.met(tissu(L+.45,3.3,.20,.09,24,.03,1.5),Ne,(0,1.5,z+.15),v=0)
    for x,w in((-2.0,.55),(1.7,.75)):b.box(w,.5,.95,M_,(x,1.0,z+.55),v=0);b.met(tissu(w+.12,.6,.14,.06,8,.02,3),Ne,(x,1.0,z+1.08),v=0)
    # entree
    b.box(1.7,.30,2.05,P,(0,-.05,1.02),b=.03);b.box(1.24,.10,1.78,mat('#2f5a55',.4,'bois',1,.3,.2,coat=.4),(0,-.20,.92),b=.02);b.box(.02,.12,1.78,mat('#14282a',.6),(0,-.205,.92))
    for q in(-1,1):b.box(.40,.03,.62,lum('#ffcf8a',1.6,True),(q*.31,-.25,1.28),b=.01);b.met(sph(.035,12),La(),(q*.07,-.28,.86),v=0)
    b.box(2.1,.9,.10,P,(0,-.36,2.10),b=.03);b.met(tissu(2.14,.92,.14,.06,16,.02,2),Ne,(0,-.36,2.21),v=0);b.met(texte('IMMEUBLE  13',.17,.03,'fira-sans-700'),La(),(0,-.84,2.10),v=0) if 0 else None
    # voisins sombres, trottoir, reverberes
    D_=mat('#2b3550',.9,'brique',.35,.4,.3);R=random.Random(3)
    for q in(-1,1):
        for k in range(3):w=R.uniform(3.4,4.6);h=R.uniform(6.5,10.5);x=q*(L/2+.2+w/2+k*4.8);b.box(w,3,h,D_,(x,2.4+k*.5,h/2),v=.1);b.met(tissu(w+.2,3.1,.2,.09,10,.03,2),Ne,(x,2.4+k*.5,h+.08),v=0);[b.box(.55,.04,.75,lum('#ffb45a',.8,True) if R.random()<.22 else mat('#141d30',.15,coat=.8),(x+(i-1)*1.1,.88+k*.5,1.4+j*1.5)) for i in range(3) for j in range(int(h/1.55)-1)]
    V,N,F=tissu(44,16,.5,.1,60,.10,.5);b.met((V,N,F),Ne,(0,-6.2,-.24),v=0)
    for x in(-3.9,3.9):b.met(tube([(x,-2.2,0),(x,-2.2,3.2)],[.06,.035],10),mat('#1c2630',.4,met=.5),v=0);b.met(lathe([(.04,0),(.15,.04),(.19,.30),(.22,.32),(.06,.46),(0,.48)],20),lum('#ffd08a',5,True),(x,-2.2,3.18),v=0);b.met(sph(.2,12,(1,1,.4)),Ne,(x,-2.2,3.66),v=0)
    groupe('f',b.fin('facade'))
def fenetres(f):
    """f(etage,colonne) -> allumee ?"""
    for (e,k,on),w in FEN.items():voir(w,bool(f(e,k))==bool(on))
def aire(nom):
    l=D.lights.new(nom,'AREA');l.shape='DISK';o=D.objects.new(nom,l);COL.objects.link(o);return o
def eclaire(o,p,cible,c,f,t=.6):o.hide_render=f<=0;o.location=p;vers(o,Vector(p)-Vector(cible));o.data.color=lin(c);o.data.energy=f;o.data.size=t
if __name__=='__main__':
    nom,out=sys.argv[1:3];K,F_=aire('k'),aire('f');N_=dict(ciel=['#4a6a8a','#35547a','#22385f','#141f40'],sol=((.3,-.6,.6),'#8fb4ff',.12,4),halo=('#fff',0,0),brume=('#0f1a30',60,0,0),amb=.35,expo=.5);H={}
    if nom.startswith('p'):palier(nom[1:]);nom[1:]=='3' and escalier();lumiere(N_);eclaire(K,(PX(nom[1:])+1.2,-2.2,2.8),(PX(nom[1:]),0,1),'#ffd9a0',55);x=PX(nom[1:]);eclaire(F_,(x-2.5,-2.5,2),(x,0,1),'#7fb8d8',35,1.4);cadre((x-(1.2 if nom=='p3' else .0),-5.0,1.5),(x-(1.0 if nom=='p3' else 0),0,1.25),50,f=11)
    elif nom=='c':
        O=cuisine();lumiere(N_);x,y=TC;eclaire(K,(x,y,1.72),(x,y,0),'#ffc77a',42,.3);eclaire(F_,(-.5,CY-2.5,2.6),(0,CY+1.5,1),'#ffd9b0',50,1.6)
        for k,(p,r) in enumerate((((-1.86,CY+1.1,0),PI/2),((x-.80,y-.05,0),PI/2),((x+.80,y+.1,0),-PI/2))):O['ch%d'%k].location=p;O['ch%d'%k].rotation_euler=(0,0,r)
        for k,a in enumerate((2.9,.2,4.5)):O['ta%d'%k].location=(x+.32*math.cos(a),y+.32*math.sin(a),.67)
        O['bou'].location=(-.36,CY+2.6,.91);O['cha'].location=(1.75,CY+2.2,.95);O['cha'].rotation_euler=(-.2,0,-.45);O['poi'].location=(x,y,.66);O['fis'].location=(x,y,.76);[setattr(O[k],'location',(0,0,-9)) for k in('cou','tel','pla','lan')];cadre((-.2,CY-3.0,1.75),(.05,CY+1.9,1.05),58,f=11)
    elif nom=='f':facade();fenetres(lambda e,k:(e*7+k*3)%5!=0);n=Neige();n.met(3,(0,FY-3.5,6),(14,7,13));lumiere(dict(N_,ciel=['#5a6a96','#33487c','#1c2b58','#0f1838'],etoiles=1.2,amb=.55));cadre((0,FY-17,3.2),(0,FY,5.6),46,f=16)
    moteur(540,960,8,False);S.render.filepath=out;bpy.ops.render.render(write_still=True)
