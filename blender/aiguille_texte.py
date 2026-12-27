"""« Sans aiguilles » : la grille de temps. Tout (images, sous-titres, son) part d'ici.
VOIX : (prise, debut, fin dans la prise, instant du film, sous-titres [(decalage, texte)])   PLANS : (nom, debut)"""
FPS=24
N_='rvLnYU6JtTiSOOSAU4dk';F_='Yd9EO1y4MklquKm0Jn99';J_='bwHRaHgbysVIZPDit6P3';A_='9jVdARp9WHUNdC6nw97m';T_='9n1jLXKsWEEiqMBYmcpN';G_='OWlNseq64fwpG88UsqYe'
H_='rg3bd1xc7JP4yfQ9ZJfl'                                                                          # prises de l'ouverture
VOIX=[(H_,.0,1.42,.04,[(0,'Ça, c’est ma voisine.')]),(H_,1.80,3.72,1.62,[(0,'Lui, il décroche'),(1.18,'la LUNE.')]),(H_,4.06,6.05,3.68,[(0,'Elle, elle gèle'),(1.05,'tout le quartier.')]),
(H_,6.44,9.0,5.74,[(0,'Ici, à midi…'),(1.36,'ta montre sonne…')]),(H_,9.21,10.95,8.36,[(0,'et ta magie'),(.80,'EXPLOSE !')]),(H_,11.30,11.78,10.48,[(0,'Et moi ?')]),(H_,13.50,13.90,11.95,[(0,'Rien.')]),(H_,14.38,15.18,12.62,[(0,'J’ai pas d’aiguilles.')]),
(H_,15.57,17.13,13.46,[(0,'Du coup, je livre'),(.95,'des colis.')]),(H_,17.47,18.36,14.98,[(0,'Et ce matin-là…')]),(H_,18.77,20.30,16.42,[(0,'quelqu’un a arrêté'),(1.02,'le TEMPS.')]),
(N_,2.50,4.55,18.30,[(0,'Et je suis le seul'),(.95,'à l’avoir remarqué.')]),(N_,21.98,23.76,20.48,[(0,'Il est 11 h 59.')]),(N_,23.78,25.26,22.34,[(0,'Depuis TRÈS longtemps.')]),(H_,21.79,22.70,24.0,[(0,'Alma était là-haut.')]),
(J_,0,1.2,24.98,[(0,'On se retrouve à midi !')]),(J_,1.84,3.12,26.50,[(0,'Sois pas en retard !')]),(N_,25.26,27.08,27.92,[(0,'Alors, je monte'),(.85,'la chercher !')]),
(F_,.02,.60,29.92,[(0,'Pardon !')]),(F_,1.30,1.90,30.95,[(0,'Pardon !')]),(F_,2.47,3.32,31.95,[(0,'Pardon, madame !')]),
(N_,27.20,30.28,33.72,[(0,'Sauf que là-haut…'),(1.35,'je suis pas le seul à bouger.')]),(N_,30.29,31.42,36.95,[(0,'La Trotteuse.')]),(N_,31.43,33.28,38.15,[(0,'Elle mange ceux'),(.80,'qui sont en retard.')]),
(T_,.18,2.14,40.15,[(0,'« Tu es… en retard. »')]),(H_,24.70,26.36,42.22,[(0,'Normal.'),(.72,'Ma montre est cassée.')]),(T_,3.26,5.60,45.90,[(0,'« Sans magie…'),(1.25,'tu n’es RIEN. »')]),(F_,7.14,8.30,48.35,[(0,'Sans magie, ouais…')]),(F_,9.06,10.46,50.36,[(0,'Mais PAS sans aiguille !')]),
(F_,11.54,12.84,60.02,[(0,'Désolé pour le retard.')]),(F_,13.78,14.36,61.62,[(0,'Alma ?')]),(A_,.10,1.34,62.35,[(0,'Tu es en retard.')]),(F_,15.30,16.52,63.70,[(0,'De… de combien ?')]),(A_,2.58,3.58,65.0,[(0,'Soixante ans.')]),
(A_,4.98,7.94,66.12,[(0,'J’ai arrêté le temps…'),(1.45,'pour qu’il reste endormi.')]),(F_,17.59,18.12,69.18,[(0,'Qui ça ?')]),(A_,8.89,12.32,69.78,[(0,'Félix… cette aiguille…'),(2.05,'tu l’as prise OÙ ?')]),(F_,18.96,19.80,73.28,[(0,'…Quelle aiguille ?')]),
(G_,.16,2.32,76.95,[(0,'« IL EST…'),(1.15,'MIDI. »')]),(F_,20.80,21.52,79.35,[(0,'Oups.')])]
PLANS=[('dragon',0),('voisine',1.04),('lune',1.60),('lune2',2.60),('gele',3.67),('gele2',4.71),('cadran',5.71),('minuit',7.31),('envol',8.36),('fleurs',8.89),('maisons',9.42),('moi',10.42),('essaie',11.49),('vide',12.54),('colis',13.51),('stop',15.0),('quoi',16.90),
('fige',18.13),('croissant',19.40),('tour',20.45),('attend',22.25),('almahaut',23.90),('alma',24.92),('alma2',26.44),('monte',27.86),('dos',28.75),('msaut',30.45),('dame',31.70),('corniche',32.95),('seul',33.68),('derriere',35.15),
('trotteuse',36.80),('mange',38.10),('retard',40.05),('normal',42.12),('attaque',43.92),('vole',44.95),('rien',45.82),('peur',47.10),('ouais',48.28),('arrache',49.48),('epee',50.33),('charge',51.77),('parade',52.77),('glisse',53.86),('saut',54.88),('eclairs',55.90),('coup',57.0),('pause',58.0),('explose',59.0),
('desole',59.95),('porte',61.35),('vieille',62.25),('combien',63.62),('soixante',64.92),('endormi',66.05),('paupiere',67.55),('quica',69.13),('aigu',69.74),('ou',71.70),('quelle',73.22),('oeil',74.15),('midi',76.75),('oups',79.25),('noir',80.20)]
FIN=81.6
def plans():
    L=[(n,round(a*FPS)) for n,a in PLANS]+[(None,round(FIN*FPS))];return [dict(nom=L[i][0],f0=L[i][1],f1=L[i+1][1]) for i in range(len(L)-1)]
def soustitres():
    S=[]
    for p,a,b,t,s in VOIX:
        for i,(d,x) in enumerate(s):S.append((t+d,t+(s[i+1][0] if i+1<len(s) else b-a+.18),x))
    S.sort();return [(a,min(b,S[i+1][0]) if i+1<len(S) else b,x) for i,(a,b,x) in enumerate(S)]                       # jamais deux textes a la fois
