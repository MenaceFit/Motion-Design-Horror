"""python tableur.py ../styles.xlsx : fabrique le catalogue a partir de styles.py et de vignettes/"""
import sys,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.drawing.image import Image
from openpyxl.drawing.spreadsheet_drawing import OneCellAnchor,AnchorMarker
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.utils.units import pixels_to_EMU as E
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from styles import *
NOIR,CREME,ROUGE='16141C','FBF7EF','E8472B';TEINTE={C3:'0F7C77',CD:'2F4B9A',CH:'A3262F',CM:'6A3FC4'};PALE={C3:'E3F2F0',CD:'E6EBF8',CH:'F9E6E6',CM:'EFE8FB'}
f=lambda t=10,b=False,c=NOIR,i=False:Font(name='Arial',size=t,bold=b,color=c,italic=i);p=lambda c:PatternFill('solid',fgColor=c)
al=lambda h='left',v='center',w=True:Alignment(horizontal=h,vertical=v,wrap_text=w,indent=1 if h=='left' else 0);bas=Border(bottom=Side('thin',color='DDD6C8'))
wb=Workbook()
def titre(ws,n,t,s):
    for r,h in((1,40),(2,34)):
        ws.row_dimensions[r].height=h
        for c in range(1,n+1):ws.cell(r,c).fill=p(NOIR)
    ws['A1']=t;ws['A1'].font=f(20,True,'FFFFFF');ws['A1'].alignment=al(w=False);ws['A2']=s;ws['A2'].font=f(10,False,'D9D3C7');ws['A2'].alignment=al(v='top',w=False);ws.sheet_view.showGridLines=False
def entete(ws,r,H,W):
    ws.row_dimensions[r].height=32
    for c,(h,w) in enumerate(zip(H,W),1):x=ws.cell(r,c,h);x.font=f(10,True,'FFFFFF');x.fill=p(ROUGE);x.alignment=al('center');ws.column_dimensions[L(c)].width=w
def page(ws,r):ws.page_setup.orientation='landscape';ws.page_setup.paperSize=8;ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.print_title_rows=f'{r}:{r}'
# ---------------------------------------------------------------- 1. styles
ws=wb.active;ws.title='Styles';H=['Aperçu','NOM À ME DIRE','Famille','En une phrase','Ce qu’on voit','Idéal pour','Durée d’un plan','Durée conseillée','Couleurs','Texte à l’écran','Son','Temps de calcul pour 30 s','Niveau actuel (sur 5)','Limites à connaître','Inspiré de','Notre exemple','Fichiers']
W=[16,22,16,32,40,36,12,13,26,26,26,24,12,34,28,20,34]
titre(ws,len(H),'Catalogue des styles vidéo',f'Dis-moi un nom, par exemple : « Fais-moi 30 s en COLOSSE sur un phare ». On peut en combiner deux. Aperçus tirés de nos propres films. Niveau : mon avis, pas une mesure.');entete(ws,3,H,W)
for i,x in enumerate(STYLES):
    r=i+4;n,fam=x[:2];ws.row_dimensions[r].height=146
    (phr,voit,ideal,plan,dur,coul,txt,son,ref,film,_,rendu,niv,lim,fich)=x[2:]
    noms=dict(chut='Chut',un_point='Un point',dans_cette_ville='Dans cette ville',deux_minutes='Deux minutes ; La mauvaise plonge',vitrine5='La vitrine n° 5',vitrine7='La vitrine n° 7',troisieme_dessin='La dame du troisième',ombre_de_maman='L’ombre de maman',porteur_de_lune='Le porteur de lune',ankou='Ankou',les_dessins_de_lou='Les dessins de Lou',gashadokuro='Gashadokuro',la_corde='La corde',la_case_24='La case 24',plus_pres='Plus près')
    D=[None,n,fam,phr,voit,ideal,plan,dur,coul,txt,son,rendu,niv,lim,ref,noms.get(film,film),fich]
    for c,v in enumerate(D,1):
        q=ws.cell(r,c,v);q.font=f(9 if c==17 else 10);q.alignment=al('center' if c in(3,7,8,13,16) else 'left');q.border=bas;q.fill=p(PALE[fam] if c<4 else 'FFFFFF' if i%2 else CREME)
    ws.cell(r,2).font=f(15 if len(n)<11 else 13,True,TEINTE[fam]);ws.cell(r,2).alignment=al('center');ws.cell(r,3).font=f(9,True,TEINTE[fam]);ws.cell(r,4).font=f(11,True);ws.cell(r,13).font=f(14,True,TEINTE[fam])
    v=f"vignettes/{n.replace(' ','_').replace('’','_')}.jpg"
    if os.path.exists(v):im=Image(v);im.width,im.height=104,185;im.anchor=OneCellAnchor(_from=AnchorMarker(col=0,colOff=E(7),row=r-1,rowOff=E(5)),ext=XDRPositiveSize2D(E(104),E(185)));ws.add_image(im)
    else:print('sans vignette',n)
F=len(STYLES)+3;ws.freeze_panes='C4';ws.auto_filter.ref=f'B3:{L(len(H))}{F}';page(ws,3)
# ---------------------------------------------------------------- 2. commander
wc=wb.create_sheet('Commander');titre(wc,4,'Commander une vidéo','Remplis les cases jaunes : la phrase à m’envoyer s’écrit toute seule en dessous.')
for c,w in zip('ABCD',(30,46,46,4)):wc.column_dimensions[c].width=w
R0=len(RECETTES)+3;CH_=[('Style (obligatoire)','COLOSSE','Liste déroulante : les noms de l’onglet Styles'),('Deuxième style à mélanger (facultatif)',None,'Laisse vide pour un seul style'),('Recette d’histoire (facultatif)','RÉVEIL','Liste déroulante : les noms de l’onglet Recettes'),('Durée en secondes',30,'Entre 5 et 90'),('Sujet','un village construit sur une baleine','Un lieu, un monstre, un objet, une émotion… (exemple à remplacer)'),('Voix','sans voix','sans voix ou avec ma voix')]
for i,(a,b,c) in enumerate(CH_):
    r=4+i;wc.row_dimensions[r].height=30;wc.cell(r,1,a).font=f(11,True);q=wc.cell(r,2,b);q.font=f(12,True,'0000FF');q.fill=p('FFF2A8');q.border=Border(*[Side('thin',color='C9A400')]*4);wc.cell(r,3,c).font=f(9,False,'6B6575',True)
    for k in(1,2,3):wc.cell(r,k).alignment=al()
def liste(cell,frm=None,**k):d=DataValidation(type=k.pop('type','list'),formula1=frm,allow_blank=True,showErrorMessage=True,errorTitle='Valeur non reconnue',error='Choisis une valeur proposée.',**k);wc.add_data_validation(d);d.add(cell)
liste('B4',f"Styles!$B$4:$B${F}");liste('B5',f"Styles!$B$4:$B${F}");liste('B6',f"Recettes!$A$4:$A${R0}");liste('B7','5',type='whole',operator='between',formula2='90');liste('B9','"sans voix,avec ma voix"')
wc['A11']='La phrase à copier';wc['A11'].font=f(13,True,ROUGE);wc.merge_cells('A12:C12');wc.row_dimensions[12].height=76
wc['A12']='="Fais-moi une vidéo de "&B7&" s en style "&B4&IF(B5="",""," mélangé à "&B5)&IF(B6="",""," avec la recette "&B6)&IF(B8="",""," sur : "&B8)&", "&B9&"."';wc['A12'].font=f(14,True);wc['A12'].fill=p(CREME);wc['A12'].alignment=al()
wc['A14']='Rappel du style choisi';wc['A14'].font=f(13,True,ROUGE)
for i,(t,c) in enumerate((('En une phrase','D'),('Ce qu’on voit','E'),('Idéal pour','F'),('Durée conseillée','H'),('Couleurs','I'),('Temps de calcul pour 30 s','L'),('Limites à connaître','N'))):
    r=15+i;wc.row_dimensions[r].height=44;wc.cell(r,1,t).font=f(10,True);wc.cell(r,2,f'=IFERROR(INDEX(Styles!${c}$4:${c}${F},MATCH($B$4,Styles!$B$4:$B${F},0)),"")').font=f(10);wc.merge_cells(start_row=r,end_row=r,start_column=2,end_column=3)
    for k in(1,2,3):wc.cell(r,k).border=bas;wc.cell(r,k).alignment=al()
wc.row_dimensions[22].height=44;wc['A22']='Déroulé de la recette';wc['A22'].font=f(10,True);wc['A22'].alignment=al();wc['B22']=f'=IF(B6="","Aucune recette choisie : je propose la mienne.",IFERROR(INDEX(Recettes!$C$4:$C${R0},MATCH(B6,Recettes!$A$4:$A${R0},0)),""))';wc.merge_cells('B22:C22');wc['B22'].font=f(10);wc['B22'].alignment=al()
# ---------------------------------------------------------------- 3. recettes
wr=wb.create_sheet('Recettes');titre(wr,5,'Recettes d’histoire','Un style dit à quoi ça ressemble ; une recette dit ce qui se passe. Les vues sont celles lues sur les pages publiques entre le 22 et le 26/12/2026.')
entete(wr,3,['NOM À ME DIRE','L’idée','Le déroulé','Va bien avec','Vu chez'],[28,44,70,28,34])
for i,x in enumerate(RECETTES):
    wr.row_dimensions[i+4].height=58
    for c,v in enumerate(x,1):q=wr.cell(i+4,c,v);q.font=f(13,True,ROUGE) if c==1 else f(10,c==2);q.alignment=al();q.border=bas;q.fill=p('FFFFFF' if i%2 else CREME)
wr.freeze_panes='B4';page(wr,3)
# ---------------------------------------------------------------- 4. a apprendre
wa=wb.create_sheet('Pas encore faits');titre(wa,5,'Repérés, pas encore réalisés','Je les ai étudiés mais jamais produits : si tu en veux un, le premier résultat sera un essai. Difficulté : mon estimation.')
entete(wa,3,['NOM À ME DIRE','Ce que c’est','Vu chez','Vues relevées','Difficulté'],[24,62,38,20,16])
for i,x in enumerate(AFAIRE):
    wa.row_dimensions[i+4].height=36
    for c,v in enumerate(x,1):q=wa.cell(i+4,c,v);q.font=f(12,True,'6B6575') if c==1 else f(10);q.alignment=al('center' if c>3 else 'left');q.border=bas;q.fill=p('FFFFFF' if i%2 else CREME)
wa.freeze_panes='B4';page(wa,3);page(wc,3);wc.print_title_rows=None;wc.page_setup.fitToHeight=1
for s,c in((ws,ROUGE),(wc,'F2C200'),(wr,'0F7C77'),(wa,'8A8494')):s.sheet_properties.tabColor=c
wb.save(sys.argv[1]);print('ok',len(STYLES),'styles')
