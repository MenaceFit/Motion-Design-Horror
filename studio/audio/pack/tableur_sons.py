"""python tableur_sons.py <pack.json> sortie.xlsx"""
import sys,json
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as gl
from liste import L,Y
P={r['nom']:r for r in json.load(open(sys.argv[1]))};wb=Workbook();F='Arial';N='17151F';R='E8472B';B=Border(bottom=Side('thin',color='DDD2C2'))
def page(ws,titre,sous,H,W,D,lien=()):
    ws.sheet_view.showGridLines=False;n=len(H)
    for r,(t,s,h) in enumerate(((titre,16,28),(sous,9,34)),1):
        ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=n);c=ws.cell(r,1,t);c.font=Font(name=F,size=s,bold=r==1,color='FFFFFF' if r==1 else 'CFC8BE');c.alignment=Alignment(vertical='center',wrap_text=True,indent=1);ws.row_dimensions[r].height=h
        for k in range(1,n+1):ws.cell(r,k).fill=PatternFill('solid',fgColor=N)
    for k,(h,w) in enumerate(zip(H,W),1):c=ws.cell(3,k,h);c.font=Font(name=F,size=9,bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor=R);c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True);ws.column_dimensions[gl(k)].width=w
    ws.row_dimensions[3].height=26
    for i,d in enumerate(D):
        m=1
        for k,v in enumerate(d,1):
            c=ws.cell(4+i,k,v);c.font=Font(name=F,size=9.5,bold=k==1,color='1F7A74' if k==1 else '22202A');c.alignment=Alignment(vertical='center',wrap_text=True,horizontal='center' if isinstance(v,(int,float)) else 'left');c.border=B
            if i%2:c.fill=PatternFill('solid',fgColor='FBF6EC')
            if isinstance(v,str) and v.startswith('http'):c.hyperlink=v;c.font=Font(name=F,size=9.5,color='1155CC',underline='single')
            m=max(m,-(-len(str(v or ''))*1.12//W[k-1]))
        ws.row_dimensions[4+i].height=max(20,13.5*m+5)
    ws.freeze_panes='B4';ws.auto_filter.ref=f'A3:{gl(n)}{3+len(D)}';ws.page_setup.orientation='landscape';ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr.fitToPage=True
M=json.load(open('musiques.json'));w=wb.active;w.title='Musiques';page(w,'Musiques de la vidéo de référence','Identifiées par empreinte Shazam sur la bande son séparée de la voix. « Confirmé » : au moins deux passages concordants. Les liens mènent à la fiche ou à l’écoute ; vérifie la licence avant de publier.',['Titre','Artiste','Passages dans la vidéo','Rôle dans le récit','Fiabilité','Droits','Où la trouver','Équivalent libre à chercher'],[30,24,24,32,32,42,74,38],M['titres'])
w=wb.create_sheet('Bruitages');nom={'01_portes':'Portes','02_chocs':'Chocs','03_souffles':'Souffles','04_corps':'Corps et tissus','05_objets':'Objets','06_ambiances':'Ambiances','07_cinema':'Cinéma (synthèse)'};D=[]
for r in L:
    q=P.get(r[1])
    if q:D.append([r[1],nom[r[0]],r[6],r[5].replace('—','pas repéré, ajouté pour nous'),'Reconnu' if q['score']>=.3 else 'À écouter avant usage',q['duree'],f"{r[0]}/{r[1]}.wav",'CC0 (domaine public), Freesound',f"« {q['titre']} », {q['auteur']}",f"https://freesound.org/s/{q['id']}/"])
import wave,os
def duree(f):
    with wave.open(f) as w:return w.getnframes()/w.getframerate()
for d,n,t,u in Y:D.append([n,nom[d],u,t.replace('—','pas repéré, ajouté pour nous'),'À nous, non écouté',round(duree(os.path.join(sys.argv[3],d,n+'.wav')),2),f'{d}/{n}.wav','À nous : synthétisé par notre code','synth.py',None])
page(w,'Bruitages : la bibliothèque','Tous les fichiers sont dans pack_sfx.zip (WAV 48 kHz). « Reconnu » : un détecteur retrouve bien le bruit annoncé ; « À écouter » : il hésite. Les moments sont en secondes dans la vidéo de référence : type de son détecté automatiquement et recoupé avec l’image, donc un équivalent, pas le fichier d’origine.',['Nom à me dire','Famille','Quand l’utiliser','Moments dans la référence (s)','Contrôle automatique','Durée (s)','Fichier','Licence','Son d’origine','Lien'],[24,18,34,30,20,10,36,26,38,34],D)
w=wb.create_sheet('Recette sonore');page(w,'Comment la référence monte ses sons','Ce que j’ai mesuré ou observé, puis la règle à appliquer chez nous.',['Règle','Ce qu’on constate dans la référence','Ce qu’on fera'],[30,70,70],M['regles'])
wb.save(sys.argv[2]);print(len(D),'bruitages')
