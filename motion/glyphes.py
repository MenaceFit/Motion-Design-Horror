"""python glyphes.py <archivo standard woff2> : contours Archivo sur une grille largeur x graisse, meme nombre de points partout, donc interpolables.
Sortie polices/glyphes.json : {axes, g:{car:{a:[[avance par graisse] par largeur], c:'MLQZ..', p:[[[x,y..] par graisse] par largeur]}}, crenage}"""
import sys,json
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
CAR="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789ÀÂÇÉÈÊÎÔÛàâçéèêëîïôûù.,:;!?'’«»%+-–—/&()#€×→…œŒÊ "
WD,WG=[62,100,125],[100,400,900]
sor={}
for i,wd in enumerate(WD):
    for j,wg in enumerate(WG):
        f=instancer.instantiateVariableFont(TTFont(sys.argv[1]),dict(wdth=wd,wght=wg),overlap=instancer.OverlapMode.KEEP_AND_DONT_SET_FLAGS);gs=f.getGlyphSet();cm=f.getBestCmap();U=f['head'].unitsPerEm
        for ch in CAR:
            if ord(ch) not in cm:continue
            q=DecomposingRecordingPen(gs);gs[cm[ord(ch)]].draw(q);c='';p=[]
            for op,a in q.value:
                if op=='qCurveTo':
                    a=list(a)
                    if a[-1] is None:raise SystemExit('contour sans point sur courbe '+ch)
                    for k in range(len(a)-1):
                        e=a[k+1] if k==len(a)-2 else ((a[k][0]+a[k+1][0])/2,(a[k][1]+a[k+1][1])/2);c+='Q';p+=[*a[k],*e]
                elif op in('moveTo','lineTo'):c+='M' if op=='moveTo' else 'L';p+=a[0]
                else:c+='Z'
            g=sor.setdefault(ch,dict(c=c,a=[[0]*3 for _ in WD],p=[[0]*3 for _ in WD]))
            assert g['c']==c,(ch,wd,wg);g['a'][i][j]=round(gs[cm[ord(ch)]].width/U,4);g['p'][i][j]=[round(v/U,4) for v in p]
json.dump(dict(wd=WD,wg=WG,g=sor),open('polices/glyphes.json','w'),separators=(',',':'),ensure_ascii=False);print(len(sor),'glyphes')
