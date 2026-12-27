"""« Sans aiguilles » : la grille de temps. Tout (images, sous-titres, son) part d'ici.
VOIX : (prise, debut, fin dans la prise, instant du film, sous-titres [(decalage, texte)])   PLANS : (nom, debut)"""
FPS=24
N_='rvLnYU6JtTiSOOSAU4dk';F_='Yd9EO1y4MklquKm0Jn99';J_='bwHRaHgbysVIZPDit6P3';A_='9jVdARp9WHUNdC6nw97m';T_='9n1jLXKsWEEiqMBYmcpN';G_='OWlNseq64fwpG88UsqYe'
VOIX=[(N_,.02,1.80,1.00,[(0,'Quelqu’un a arrêté'),(.75,'le temps.')]),(N_,2.50,4.55,2.95,[(0,'Et je suis le seul'),(.95,'à l’avoir remarqué.')]),
(N_,5.10,7.42,5.15,[(0,'Ici, chacun naît'),(1.05,'avec une montre.')]),(N_,7.54,10.66,7.50,[(0,'À midi, elle sonne…'),(1.40,'et ta magie se réveille !')]),(N_,10.82,11.62,10.75,[(0,'La mienne ?')]),(N_,12.14,13.02,11.80,[(0,'Pas d’aiguilles.')]),
(N_,13.14,15.74,12.90,[(0,'Du coup, moi…'),(1.05,'je livre des colis.')]),(N_,15.86,18.34,15.55,[(0,'Et le temps, lui…'),(1.25,'il m’a oublié.')]),(N_,18.56,21.30,18.10,[(0,'Ce matin, Alma est montée'),(1.30,'réparer la grande horloge.')]),
(J_,0,3.44,20.90,[(0,'On se retrouve à midi !'),(2.15,'Sois pas en retard !')]),(N_,21.98,23.76,24.45,[(0,'Il est 11 h 59.')]),(N_,23.78,25.26,26.45,[(0,'Depuis TRÈS longtemps.')]),(N_,25.26,27.08,28.10,[(0,'Alors, je monte'),(.85,'la chercher !')]),
(F_,.02,.60,30.35,[(0,'Pardon !')]),(F_,1.30,1.90,31.55,[(0,'Pardon !')]),(F_,2.47,3.32,32.75,[(0,'Pardon, madame !')]),
(N_,27.20,30.28,35.70,[(0,'Sauf que là-haut…'),(1.35,'je suis pas le seul à bouger.')]),(N_,30.29,31.42,39.00,[(0,'La Trotteuse.')]),(N_,31.43,33.28,40.20,[(0,'Elle mange ceux'),(.80,'qui sont en retard.')]),
(T_,.18,2.14,42.25,[(0,'« Tu es… en retard. »')]),(F_,4.02,5.90,44.35,[(0,'Normal.'),(.75,'J’ai pas de montre.')]),(T_,3.26,5.60,48.60,[(0,'« Sans magie…'),(1.25,'tu n’es RIEN. »')]),(F_,7.14,8.30,51.15,[(0,'Sans magie, ouais…')]),(F_,9.06,10.46,53.25,[(0,'Mais PAS sans aiguille !')]),
(F_,11.54,12.84,64.00,[(0,'Désolé pour le retard.')]),(F_,13.78,14.36,66.35,[(0,'Alma ?')]),(A_,.10,1.34,67.25,[(0,'Tu es en retard.')]),(F_,15.30,16.52,68.95,[(0,'De… de combien ?')]),(A_,2.58,3.58,70.30,[(0,'Soixante ans.')]),
(A_,4.98,7.94,71.75,[(0,'J’ai arrêté le temps…'),(1.45,'pour qu’il reste endormi.')]),(F_,17.59,18.12,74.75,[(0,'Qui ça ?')]),(A_,8.89,12.32,75.40,[(0,'Félix… cette aiguille…'),(2.05,'tu l’as prise OÙ ?')]),(F_,18.96,19.80,78.95,[(0,'…Quelle aiguille ?')]),
(G_,.16,2.32,83.20,[(0,'« IL EST…'),(1.15,'MIDI. »')]),(F_,20.80,21.52,85.85,[(0,'Oups.')])]
PLANS=[('vie',0),('fige',1.0),('croissant',2.8),('montres',5.05),('magie',7.4),('vide',10.6),('colis',12.75),('oublie',15.4),('tour',18.0),('alma',20.8),('attend',24.3),('monte',28.0),('pigeon1',30.2),('pigeon2',31.45),('pigeon3',32.65),('corniche',34.4),('seul',35.6),('trotteuse',38.9),('retard',42.1),('normal',44.2),('attaque',46.2),('vole',47.3),('rien',48.4),('ouais',51.05),('arrache',52.15),('epee',53.1),('charge',54.7),('parade',55.9),('glisse',57.0),('saut',58.1),('eclairs',59.4),('coup',60.4),('pause',61.6),('explose',62.75),('desole',63.85),('porte',65.5),('vieille',67.05),('combien',68.8),('soixante',70.1),('endormi',71.6),('quica',74.65),('ou',75.3),('quelle',78.8),('oeil',79.7),('midi',83.0),('oups',85.75),('noir',86.75)]
FIN=88.0
def plans():
    L=[(n,round(a*FPS)) for n,a in PLANS]+[(None,round(FIN*FPS))];return [dict(nom=L[i][0],f0=L[i][1],f1=L[i+1][1]) for i in range(len(L)-1)]
def soustitres():
    S=[]
    for p,a,b,t,s in VOIX:
        for i,(d,x) in enumerate(s):S.append((t+d,t+(s[i+1][0] if i+1<len(s) else b-a+.18),x))
    S.sort();return [(a,min(b,S[i+1][0]) if i+1<len(S) else b,x) for i,(a,b,x) in enumerate(S)]                       # jamais deux textes a la fois
