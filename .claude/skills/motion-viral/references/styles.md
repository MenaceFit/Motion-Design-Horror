# Catalogue des styles viraux

Vues relevées le 22/12/2026 (TikTok via recherche ; X via la page de classement revid.ai, donc de seconde main). « Vu » = planche d'images examinée, pas la lecture en temps réel. « Fait » = technique déjà codée dans ce dépôt. Les autres sont des recettes **non testées ici**.

## A. Motion design abstrait

| Style | Référence | Vues | Ce qui accroche | Recette | État |
|---|---|---|---|---|---|
| Showreel 15 s | @stephanlivera ; @ajith_io ; MOVE | 1,7 M ; 546 k ; n. c. | une technique par temps, couleurs plein écran | tout `un-point.mjs` | Fait |
| Typo variable | mêmes | | lettres qui s'élargissent en onde | `s2`, `mot({f})` | Fait |
| Courbes A → B | @stephanlivera, @himanshutwtxs | 1,7 M ; 271 k | pédagogie visuelle immédiate | `s3` | Fait |
| Motif Bauhaus / Truchet | @condzxyz | 97 k | retournement en vague | `s5` | Fait |
| Relief de cubes + bille | @leonabboud, @shneural | 77 k ; 1,7 M | onde déclenchée par l'impact | `s6` | Fait |
| Particules sphère → tore → galaxie | @ajith_io, @darel023 | | nuage qui prend forme | `s7`, traînées = segment t → t−0,022 | Fait |
| Liquide | @condzxyz, @leonabboud | | fusion des gouttes | `s12`, isolignes de champ | Fait |
| Chrome 3D | @shneural (I make it loud), @hello_amani | 1,7 M ; n. c. | reflets, objet qui tourne derrière un titre | `blender/chrome.py` + `s13` | Fait |
| Simulations (fractale, fluide, N corps) | @suna_gaku | 1,1 M | « chaque image est calculée » affiché à l'écran | WebGL ou numpy ; panneau de code à droite | À faire |

## B. Produit et marque

| Style | Référence | Vues | Recette | État |
|---|---|---|---|---|
| Interface qui vit (lecteur, clic, notification) | @itskeo5 ; @willll.ia (FR) | 1,06 M ; 507 k | carte inclinée, curseur, onde au clic, halo coloré ; `s8` | Fait |
| Lancement façon keynote | Baguette Pro (@RaphaelAubryy) | 16 k | fond blanc, un objet, une phrase courte par plan, humour ; plans lents | À faire |
| Appli mascotte pixel | TixFox (@achxvi) | 22 k | aplats vifs, cartes à contour noir, mascotte en pixels | À faire |
| Film de bureau | @rileybrown ; Enter | 925 k ; 2,3 M | Blender : bureau, lumière de fenêtre, écran qui raconte, jour → nuit | À faire (matériaux et lumière prêts) |
| Données animées | @leonabboud | 77 k | compteur à rouleaux, barres en ressort, courbe à point lumineux ; `s9` | Fait |

## C. Récit et explication

| Style | Référence | Vues | Recette | État |
|---|---|---|---|---|
| « Dans cette ville… » en blocs | @storyenblocs (FR) ; @blockystoryen | 1,14 M ; 1,19 M | règle étrange, ville colorée, monstre géant, question finale ; `blender/ombre.py` | Fait |
| Horreur en huis clos | @jimstoriez | 4,2 M | 36 s, une pièce, un message, chute au dernier plan, coupe avant la réponse ; couloir de `blender/dessins.py` | Fait |
| Récit à choix, partie 2 | @stickman.deadzone | 1,7 M | carton final : deux boutons, « les commentaires décident » ; `choix()` dans `scenes/lou.mjs` | Fait |
| Drame sombre | @negu.story | 1,05 M | pluie, contre-jour rouge, yeux lumineux | À faire |
| Dessin animé en coupe | @kemal.hibatullah (reproduit un format annoncé à 16 M) | 1,4 M | contour brun épais, sol en coupe, étiquette « Jour N » ; `s11` | Fait |
| Et si… en 3D | @whatif.sim ; You Built It (58,6 M cumulés selon Subclip) | 2,2 M | question, personnage + mascotte, chiffres affichés | À faire |
| Zoom infini | Zénon (@anxuanng) | 24 M | niveaux emboîtés autour d'un seul point fixe ; `scenes/plus-pres.mjs`, voir plus bas | Fait |
| Même sujet, époques différentes | Phare (@aollivier82) | 637 k | un cadrage fixe, balayage qui change le rendu (fil de fer, pixel, faible polygone, réaliste) | À faire |
| Clip illustré trame | @donaldjewkes | 3,4 M | 4 encres, trame, grain papier, paroles soulignées | À faire |
| Collage d'archives | @brivael | 637 k | papier, portraits détourés, tampons rouges | À faire |

## C bis. Horreur (relevé du 22/12/2026)

Vues lues sur les pages publiques ; 16 vidéos regardées en planche de contrôle, sans le son.

| Style | Référence | Vues | Ce qui accroche | Recette | État |
|---|---|---|---|---|---|
| Dessins d'enfant + maison en 3D | mélange maison (voir plus bas) | | le monstre dessiné sort de la feuille | `scenes/lou.mjs` + `blender/dessins.py` | Fait |
| Conte détourné, découpé sur décor réel | @g0r3_6666 | 25,9 M | personnages plats et naïfs sur fond photo sombre | figures `crayon.mjs` + fond 3D | Fait (variante) |
| Légende en décor texturé | @dreadarchives1 | 3,6 M | bleu nuit contre intérieur chaud, fiche de créature, yeux rouges | `studio/films/ankou.js` | Fait |
| Vue subjective, choix final | @signalost0 ; @whatwouldyoudoooooooo ; @appalachia.horror | 3,1 M ; 4,5 M ; 2,0 M | le téléphone contredit ce qu'on voit ; deux réponses, jamais de solution | `p5` et `choix()` | Fait |
| Règles de survie | @pocketapocalipsis (ES) ; @officialunseenfiles | 5,4 M ; 2,1 M | carton « règle N », bon et mauvais geste, puis la règle est violée | `regle1..3` | Fait |
| Archive et protocole | @officialunseenfiles ; @secretzonev2 | 2,1 M ; 5 M | date, bande abîmée, schéma blanc sur noir, un seul personnage rouge | VHS, caméra N et B, pictogrammes | À faire |
| Compte à rebours | @creepydillemas | 9,2 M | horloge et minuteur affichés en permanence, 1,3 s par plan | dessin plat + minuteur | À faire |
| Dark fantasy peinte | @coupdefoudrecollectif (FR) | 2,8 M | un seul ciel cramoisi, silhouettes presque noires, traits dessinés sur la 3D | carte finale `neuf()` pour la palette | En partie |
| Collage animé | @jordans.archives | 3,9 M | papier noir et blanc, silhouettes orange, écriture nerveuse | | À faire |

### Mélanger 3D et dessin : ce qui marche

- **Une raison dans l'histoire.** Les feuilles sont punaisées dans le décor : la 2D n'est pas un effet, c'est un objet du monde.
- **La même feuille des deux côtés de la coupe.** La caméra 3D finit face au dessin ; `dessins.py trace` donne la position de la feuille en pixels ; le dessin 2D part exactement de là et remplit l'écran en 0,42 s.
- **Puis l'inverse** : le personnage dessiné existe en 3D, plat, face caméra, avec ombre portée et contre-jour. Le contraste entre lumière réaliste et gribouillage fait le malaise.
- **Trait qui bout** : 4 variantes du même dessin, changées 8 fois par seconde. La caméra, elle, reste à 24 i/s.
- **Noir jamais uni** : cire violette sur le noir, sinon la créature devient un trou.
- **Yeux et dents sans grain**, un peu émissifs : ils restent lisibles dans le noir.
- **Horreur sans sang** : règle énoncée, règle violée, indice posé tôt (ici huit feuilles au mur dès la 4e seconde, alors qu'on en compte sept).

## C ter. Crochets visuels d'horreur (relevé du 23/12/2026, vues lues sur les pages publiques)

| Compte | Vidéo | Vues | Ce que montre la première seconde | À reprendre |
|---|---|---|---|---|
| limitswrldd | créatures des grands fonds | 188,5 M | descente verticale, profondeur affichée en mètres | compteur + lumière qui meurt |
| vaporama_vision | seul dans l'eau noire (3D originale) | 48,4 M | bassin sans fin, eau noire, quelques lampes | lieu vide, une seule source de lumière |
| kristi_krabz | défilement des profondeurs | 42,4 M | objet familier à l'échelle, puis plus bas | silhouette humaine comme mètre étalon |
| simulator_universe | tomber d'un paquebot | 31,0 M | le corps bascule déjà à l'image 1 | commencer pendant l'action, pas avant |
| mrfriend_horror | thalassophobie, vue subjective | 30,1 M, 19,4 M | tes pieds au-dessus du vide ; dernière image : un œil géant | corps du spectateur dans le cadre |
| storiesbyandrew | mini-personnages en papier, image par image | 16,9 M | une main réelle ouvre un petit monde | maquette, mouvement saccadé |
| 317amstoriess | routier, « RULE 1 » | 3,6 M | visage collé au pare-brise | une règle + une horloge permanente |
| white_lais | six légendes japonaises | 5,7 M (160 k enregistrements) | tous les monstres alignés | chapitres numérotés = enregistrements |

Quatre crochets sûrs :
1. **Menace visible, personnage aveugle.** L'œil s'ouvre sous les palmes pendant que le texte parle d'autre chose.
2. **Interdit + objet en train de désobéir.** « N'ouvre jamais la case 24 » alors que des doigts la poussent.
3. **Texte déjà posé à l'image 1.** Un sous-titre qui s'anime laisse une vignette vide : le démarrer 0,8 s en avance.
4. **Compteur qui ne doit pas atteindre un chiffre annoncé** (100 m, 24 décembre) : le spectateur attend.

### Recettes associées
- **Boucle parfaite par mise en abyme** (`blender/case24.py`) : rendre l'image 0, la coller sur l'objet miniature du dernier plan, finir caméra calée dessus, puis fondre l'image 0 sur ses quatre coins projetés (`trace`).
- **Théâtre de papier** : 3 à 5 couches PNG à fond transparent dans une boîte, une lampe devant, une dans la profondeur ; le personnage change de pose 8 fois par seconde, la caméra reste à 24.
- **Descente infinie** (`blender/corde.py`) : relief périodique (16 m) et décor qui défile ; caméra fixe, brume et lumière réglées par la profondeur.
- **Révélation d'échelle** : gros plan 3D, puis coupe 2D avec zoom arrière exponentiel ; la silhouette jaune cerclée reste repérable jusqu'au bout.

## C quater. Folklore et crochets sonores (relevé du 23/12/2026, vues lues via l'API de recherche TikTok)

| Compte | Vidéo | Vues | Crochet |
|---|---|---|---|
| dreadarchives1 | El Silbón | 20,7 M (355 k enregistrements) | règle sonore **paradoxale** : « si son sifflet est loin, il est derrière toi » |
| sana.animations | El Silbón | 11,8 M | roulette de monstres, puis la même règle |
| nullnuclearbr | El Silbón | 7,7 M | monstres en cages, « l'un s'est échappé », « listen closely » |
| belike_ren | femme à la bouche fendue | 5,1 M (163 k partages en 37 s) | « dis non, elle te tue ; dis oui… » : aucune bonne réponse |
| dreadarchives1 | Gashadokuro | 0,76 M | environ cinq secondes de champ vide avant le monstre : crochet trop lent |

Le Gashadokuro de `blender/gashadokuro.py` reprend le mécanisme (une règle qu'on entend), pas les images :
1. **Une règle que l'oreille vérifie** : « tant que tu l'entends, tu es en sécurité ». Le bruit commence avant 0,2 s.
2. **Puis on retire le son.** Coupe franche : le silence devient l'événement. La dernière phrase (« tu l'entends encore ? ») se joue dans le silence et la boucle répond.
3. **Le son se voit** : onomatopées sur chaque choc, onde en haut de l'image qui devient plate. Le film reste lisible sans le son.
4. **Un seul fichier de temps** (`gasha-temps.json`) pour la mâchoire 3D, les lettres et la bande-son : synchronisation à l'image près.

### Recettes associées
- **Corps organique sans modèle** (`blender/squelette.py`) : champs de distance, `marching_cubes`, relief le long des normales, creux assombris par le champ lui-même ; texture `os` (Voronoï déformé) pour les fissures. Sans texture de fissures, l'os ressemble à de la pâte à modeler dès le gros plan.
- **Géant en décor** : le squelette est agrandi 6 fois et placé à 100 m, une lune derrière la tête pour découper la silhouette, brume qui s'éclaircit en altitude (`nappe`).
- **Estampe animée** (`blender/estampe.py`) : passe lumière + normales en une image, contours par gradient des normales, tailles d'ombre par sinus déformé, 12 i/s ; ciel dégradé, soleil plat, bandes de brume et grain de bois en 2D.
- **Pose par matrice monde** (`Geant.tete_a`) : on place la tête là où le cadre l'exige, le corps suit.

## C quinquies. Personnage attachant et un gag par plan (relevé du 23/12/2026)

Deux références disséquées image par image, fournies par l'utilisateur : une histoire de cityofmoussa (184 s) et « El Silbón » de nullnuclearbr (61 s). On reprend la grammaire, jamais les personnages, noms ou décors.

| Point mesuré | cityofmoussa | nullnuclearbr |
|---|---|---|
| Rythme | environ 105 coupes en 170 s : un plan de 1,7 s, une idée | plus lent, texte par blocs courts en capitales |
| Accroche | une porte lumineuse s'ouvre sur la ville en 0,8 s | rangée de tubes à monstres, curseur, « lequel s'est échappé ? », puis nom + ordre de 2 à 3 mots |
| Attachement | un héros perdant, visage dessiné très expressif | « toi », deuxième personne |
| Structure | règle du monde, 3 exemples, héros raté, 3 échecs, interdit, transgression, retournement, « il en reste six » | lieu et heure, règle donnée par un ancien, signes, apparition, fuite, preuve au matin |
| Couleur | chaud, gris-vert à la menace, bleu nuit, lumière du pouvoir, retour au chaud | noir, néon rouge |
| Sous-titres | demi-gras blanc arrondi, contour noir doux, 2 à 5 mots, vers 62 % de la hauteur | capitales, halo blanc, un mot rouge |

### Ce que j'en ai tiré (film `vitrine7.py`)

- **Le visage fait la moitié du film.** `blender/visage.py` le redessine à chaque image : ouverture de chaque œil, direction du regard, pupille, sourcils, 12 bouches, sueur, cernes. Un gros plan demi-paupières après une phrase plate vaut un gag.
- **La règle énoncée porte le piège.** « Surveille sa tête, pas son corps » : le spectateur comprend avant le héros, et c'est lui qui a peur.
- **Trois exemples drôles avant la peur.** Ils installent le monde, puis le quatrième tourne mal.
- **Le défaut du héros le sauve** (la vieille lampe à huile de mamie), et le folklore réel donne la chute : la rokurokubi boit l'huile des lampes.
- **Finir sur un manque** : « Plus que six », puis une vitrine vide.
- **Script de couleur écrit avant les plans** : cinq éclairages (`JOUR, SOIR, NUIT, NOIR, MATIN`) partagés par tous.
- **Trois lumières par plan** : principale, contre-jour coloré, lampe tenue par le héros. Le décor seul ne suffit jamais à éclairer un visage.

- **Étalonner plan par plan au montage** (`montage7.py`, table `ETAL`) : une nuit rendue en 3D sort terne et grise. Gamma 0,76, saturation 1,30, ombres bleues, lumières chaudes. Débruiter un peu avant d'éclaircir. Aucun recalcul 3D.
- **Un mot fort en couleur par phrase** : rouge pour la menace, or pour la règle ou le gag. Jamais de texte sur une bouche.
- **Repères de série** : plaque de laiton « RÈGLE N° 1 », puis compteur des sept vitrines à la fin, la 7 cochée.
- **La chute se montre, elle ne se dit pas** : « La cinq est vide » a son propre plan, vitrine ouverte, drap au sol, traces humides qui viennent vers la caméra.
- **Caméra ajoutée au montage** : zoom de 5 % amorti à la coupe, secousse sur le cri, tremblement pendant la course.

### Pourquoi « Gashadokuro » n'a pas plu

Aucun visage auquel s'attacher, 7 plans en 34 s, décor vide, rouge et noir du début à la fin, une règle sans retournement. La qualité du monstre ne compense pas.

### Zoom infini : ce qui le fait marcher

- Le portail suivant est centré sur **le même point fixe** à tous les niveaux : sinon la caméra change de direction à chaque passage et la coupe se sent.
- Zoom exponentiel (`Z ** -u`), vitesse presque constante, avec une légère retenue à l'arrivée de chaque niveau.
- Dessiner 5 niveaux à la fois (un derrière, quatre devant) : avec moins, un portail lointain apparaît noir.
- Le niveau suivant doit **déjà être le décor** du précédent (la façade est la maison de la ville), pas une image collée.
- Boucle : le dernier niveau est le premier. Tout mouvement ambiant (neige, regard) a une période qui divise la durée du film.
- Au second passage, changer un détail (ici l'enfant lève les yeux et sourit) : c'est la chute, et la raison de revoir.

## C sexies. Échelle épique et question mortelle (relevé du 23/12/2026)

Deux références, disséquées par planches d'images : un récit de cityofmoussa (336 s, fourni par l'utilisateur) et les 9 vidéos publiques de @horrorchoice5 (61 600 abonnés). On reprend la grammaire, jamais les personnages, noms, textes ou décors.

### Ce qui fait le niveau de l'image (cityofmoussa, 336 s)

| Point | Relevé |
|---|---|
| Montage | ~150 coupes, une toutes les 2,2 s ; −14,4 LUFS, LRA 6,9 |
| Échelle | personnage minuscule contre un décor géant (porte, falaise, pont, mer de nuages) ; un plan sur trois est un extérieur |
| Ciel | toujours présent, avec des cumulus en relief éclairés et un astre bas |
| Caméra | toujours en vol ; ouverture en montée verticale très rapide avec fort flou |
| Couleur | étalonnage crème : noirs relevés, peu de contraste, peu de saturation, halo sur les lumières ; une palette par lieu (nuit bleue, or, rose, vert d'eau) |
| Matière | bois usé, peinture écaillée, laiton |
| Sous-titres | Poppins 600 blanc, ombre douce, 2 à 5 mots, deux lignes au plus |

### Ce qui fait les vues (@horrorchoice5)

Vues lues sur la page publique : Teké Teké 1,9 M (62 s, 27 coupes), El Silbón 1,0 M (77 s), Kuchisake-onna 861 900 (72 s, 52 coupes), Dame blanche 312 600, Aka Manto 244 300, Bloody Mary 104 600, Slenderman 88 300, Krampus 83 800, animatroniques 45 100.

1. Le monstre et sa **question sans bonne réponse** dans la première seconde.
2. La règle de survie, dite en une phrase par issue (« oui : tu meurs ; non : tu meurs »).
3. Un héros **blasé, occupé à une tâche banale**, qui traite le monstre comme un contretemps.
4. Le monstre « bugue » : une réponse absurde mais logique casse sa règle.
5. Un détail planté tôt devient la solution ; le monstre finit changé ou employé, puis un dernier gag.
6. Visage du monstre vraiment inquiétant (orbites, pupilles minuscules, rangées de dents) face à un héros mignon.

C'est une corrélation sur 9 vidéos d'un seul compte, pas une preuve de cause : les titres où le héros domine le monstre sont en tête.

### Ce que j'en ai tiré (film `vitrine5.py`)

- **Dilemme tiré du vrai folklore** : l'umibōzu réclame un tonneau et s'en sert pour couler le bateau ; un tonneau sans fond le fait puiser en vain (yokai.com). La solution (le seau percé) est plantée comme un gag administratif à 10 s, payée à 45 s.
- **Gag qui grandit** : des traces de pas à essuyer, « pointure 38 », « 112 », « maison », avec une caméra qui recule de plus en plus.
- **Décor extérieur complet** en code (`port.py`) : ciel, lune, nuages fusionnés puis ridés, mer en anneaux concentriques, rue en pente, jetée, ville.
- **Deux voix à l'écran** : gardien en blanc sobre ; monstre en énormes lettres rouges qui tremblent.
- **Plan signature** : deux yeux pâles s'ouvrent sous la barque vue du ciel pendant « Rien à signaler ».

### Recettes 3D

| Effet | Recette |
|---|---|
| Mer crédible et rapide | grille polaire centrée sur le sujet (pas proportionnel à la distance), 6 sinus + harmonique, bosselage 4D qui s'éteint avec la distance, écume portée par un attribut ; rugosité .09 |
| Nuage en relief | 34 sphères fusionnées (remesh voxel), déplacement `1 − 2,6·abs(bruit)`, diffus + 22 % translucide, seulement 38 % de brume |
| Lune, soleil | disque image émissif de force 1,2 à 3,4 : au-delà AgX le blanchit |
| Géant lisible en noir | peau rugosité .13 + vernis, contre-jour de lune, yeux clairs à bord sombre, dents claires ; jamais l'émission des yeux au-dessus de .6 (disque plat) |
| Eau qui coule | tube balistique ridé + gouttes étirées selon leur vitesse, rayon très inégal, transparence selon l'angle ; des gouttes égales font « gravier » |
| Rendu doux | gamma < 1, noirs relevés de 12 à 17, ombres bleu-vert, lumières crème, halo dès 150/255, netteté locale réduite |

## C sexies. Le conte à règle impossible (@novembreville) et les marionnettes

### Ce qui a été mesuré

15 vidéos publiques lues le 24/12/2026 : de 52 k vues (la dernière, à peine en ligne) à 3,2 M. En tête : « le bleu va à celui qui fait du mal » 3,2 M (220 s), « les morts ne savent pas qu'ils sont morts » 2,3 M (148 s), « un chien n'a droit qu'à une seule phrase » 2,0 M (176 s). Dessin animé 2D à contour noir épais, grands yeux, palette d'automne, 64 à 132 coupes, soit un plan toutes les 1,6 à 2,2 s, sous-titres de deux ou trois mots, voix off d'enfant du début à la fin.

### La mécanique d'écriture (bien plus importante que le dessin)

1. **Une règle impossible en une phrase**, dite comme une évidence : « Dans [lieu], quand X, alors Y. »
2. **Deux ou trois voisins** qui vivent avec la règle : un exemple tendre, un absurde, un pratique.
3. **« Moi, c'est… »** : un enfant qui se trompe sur quelqu'un.
4. **Sa phrase cruelle**, dite à la mauvaise personne.
5. **Une fausse victoire**, puis le prix.
6. **Le vrai sens de la règle** : le spectateur revoit les plans du début autrement. Tout doit avoir été montré avant.
7. **Une dernière phrase qui sort de l'écran** et donne envie d'envoyer la vidéo à quelqu'un.

Corrélation sur un seul compte, pas une preuve de cause.

### Ce que j'en ai tiré : la série « Dans mon immeuble » (`troisieme.py`)

- **Un étage = un monstre de folklore = une vérité humaine.** L'immeuble est vertical comme l'écran, chaque épisode a sa porte, et le public peut réclamer un étage.
- **La réplique qui retourne tout est un objet** : trois tasses posées à 43 s, comprises à 92 s. Écrire l'objet d'abord, l'intrigue ensuite.
- **Le plan clé rejoue une scène vue**, d'un angle qui montre ce que l'enfant ne regardait pas (Mamie, seule à table, derrière elle).
- **Une couleur de texte par voix** : crème pour le récit, corail pour Mina, lilas pour Mamie, bleu glacé pour la dame. Un seul mot coloré par carton, aucun sur les phrases de deuil.
- **L'air du monstre est l'air du film** : plainte à la scie musicale au début, même mélodie à la boîte à musique à la fin.
- La phrase d'ouverture est une cousine assumée de « Dans ma ville » ; personnages, lieu, folklore et technique sont à nous. Ne pas aller plus près.

### Recettes de marionnettes (`poupees.py`, `immeuble.py`)

| Effet | Recette |
|---|---|
| Image par image crédible | 12 poses par seconde tenues deux images, **aucun flou**, tremblement de pose de 1 mm et de tête de 0,6° tiré au hasard à chaque image ; grain, lui, à 24 images par seconde |
| Laine tricotée | texture de mailles projetée en boîte, relief fort, léger duvet (`sheen`) ; col, poignets et ourlets en boudins plus épais |
| Regard | globe énorme, iris en relief, pupille qui se dilate, deux reflets clairs ; paupières en coques qui descendent ; sourcils en feutrine. Tout passe par `mine()` |
| Cheveux de la dame | mèches en tubes effilés de la tête au sol, fendues sur un œil ; un rideau séparé qu'on masque dès qu'elle devient humaine |
| Poupée sans squelette | reconstruire bras, jambes et bouche à chaque image à partir des points visés : 0,06 s, aucune clé d'animation à gérer |
| Monstre qui devient tendre | même modèle : cadrage de dos et contre-plongée au début, hauteur d'enfant et lumière chaude à la fin |
| Temps de rendu | les rayons coûtent tout : 612×1088, 4 échantillons, 2 rebonds, débruitage rapide = 7 à 9 s par image pour 2 cœurs. Mesurer avant de lancer (une première version à 720×1280 et 6 échantillons coûtait 15 s) |
| Deux processus | l'un part du début, l'autre de la fin (`INV=1`), chacun saute ce qui existe : pas de partage à calculer |

## C septies. Conte dessiné à l'encre et à la lumière (`studio/dessin/`, 24/12/2026)

L'utilisateur a refusé les marionnettes de laine et la durée de 2 min 10 : « j'aime pas la DA, les histoires n'ont pas besoin d'être aussi longues ». Pour cette série : dessin 2D, 45 s au plus. Montrer trois ou quatre images avant tout rendu long.

- **Aucun contour noir** : chaque pièce a une ombre douce d'un côté et un liseré clair de l'autre (`pi_`). C'est ce qui éloigne du dessin animé à trait épais.
- **Carte de lumière multipliée** (`lumiere`) : peindre en couleurs franches, puis poser une ambiance nuit et des taches de lumière. Deux lumières seulement : glace (la dame), ambre (Mamie).
- **Bords vivants** : déplacement de 1 à 2 px changé 12 fois par seconde. Au-delà, les contours paraissent déchirés.
- **Regard** : la courbe de la paupière fait l'humeur. Un cil ou un trait qui descend vers le nez = fâché ; sourcil relevé vers le centre = triste.
- **Couper une histoire** : garder la règle, l'erreur de l'enfant, le prix, le sens réel, la phrase au spectateur. Les voisins et gags sautent en premier (38 plans → 16, 130 s → 45 s).
- **Coût** : 45 s de film rendues en 4 min 30 sur 4 cœurs, contre 2 h en 3D.

## C octies. Le conte qui fait pleurer (@albertraconte0) (relevé du 24/12/2026)

30 vidéos publiques listées, 11 récits lus en entier, 3 vues en planches. En tête : « la grosse surprise » 2,4 M (142 s), « la photo de classe » 1,6 M (145 s), « dans mon village tout le monde est aveugle sauf moi » 1,0 M, « la cloche » 985 k, « la dernière journée » 964 k (109 s, 57 coupes), « les traces dorées » 880 k. Ses premières vidéos d'angoisse (« ne donne pas ton billet ») : 26 k à 48 k. Le passage au conte à règle correspond au décollage ; corrélation, pas preuve.

### La mécanique de l'émotion

1. **Une règle qui a un coût d'amour** (mentir, donner, partir, se souvenir), jamais une simple bizarrerie.
2. **L'enfant accuse la personne qui l'aime le plus.** Elle semble froide, menteuse, ou dangereuse.
3. **Un détail matériel posé tôt et sans insister** : des traces de pas, une montre, un cheveu sur un col.
4. **Relire les mots exacts de la règle** : elle disait vrai, on l'avait mal comprise.
5. **Le geste réparateur est minuscule** : remettre une perruque, poser deux doigts, éteindre une lampe.
6. **Dernière phrase courte, concrète, sans morale.** Le personnage ne dit pas qu'il est triste.

### Ce que j'en ai tiré (`studio/dessin/ombres.py`, « L'ombre de maman », 64 s)

- **Le monstre et la mère sont le même dessin**, un seul réglage `m` de 1 à 0 : les cornes étaient les épingles du chignon, montré à 17 s sur la photo.
- **L'objet** : la couverture. Preuve donnée par quelqu'un qui n'y comprend rien (« Quelle couverture ? »).
- **Le coup n'est pas l'identité, c'est le prix** : « Cent nuits que je la chassais. » Le public devine l'identité avant l'enfant ; il ne devine pas le prix.
- **Une seule mélodie** : deux octaves plus bas et deux fois plus lente pour le monstre, à sa vraie hauteur pour maman.
- **Vérifier l'originalité avant de dessiner** : une première idée (une mère qui donne ses années) a été jetée car trop proche de « mille mots ».

## C nonies. Le conte spectaculaire (« Le porteur de lune », `studio/dessin/lune.py`, 57 s)

- **Une image impossible dès l'image 1**, comprise sans texte ni son.
- **La fin sort de l'écran** : une chose que le public peut vérifier le soir même. Publier à la bonne date (pleine lune).
- **Un objet, toutes les échelles** : la lune fait 40 px puis 3 300 px de rayon ; l'échelle fait le spectacle, pas le nombre d'effets.
- **Alterner immense et intime** : vague, visage, foule, main.
- **L'indice est partout** : les taches sont des mains dès le premier plan ; un détail caché de plus à la fin.
- **La musique compte les gens** : boîte à musique quand elle est seule, cordes, cor puis chœur quand la ville arrive.

Pièges rencontrés :
- **Astre surexposé** : un halo additif posé sur le disque efface tout. Le dessiner en couronne (presque nul à l'intérieur), avant les personnages, avec un disque pas plus clair que `#f3ecd4`.
- **Maisons toutes blanches** : dans Skia, un rectangle parfait perd son remplissage inverse et le liseré couvre toute la pièce. Arrondir de 2,5 px.
- **Bras emmêlés** : une foule qui touche un objet lève les bras depuis le bas ; ne jamais les croiser depuis les côtés.

## C decies. 3D cartoon à contours (@horrorchoice5), moteur `studio/moteur/toon.js` (relevé du 26/12/2026)

11 vidéos listées ; Teké Teké 2,0 M (62 s, 27 coupes, −14,1 LUFS), El Silbón 1,2 M (76 s), Kuchisake-onna 954 k (72 s, 52 coupes). **Ce n'est pas du rendu réaliste** : chercher le photoréalisme éloigne de la référence.

| Ce qu'on voit | Comment le refaire (three.js, sans carte graphique : environ 1 s par image) |
|---|---|
| Ombre propre en deux tons, bord net | `MeshToonMaterial` + rampe de 256 points : sombre, marche étroite, puis léger dégradé dans la lumière |
| Facettes visibles | peu de segments (10 à 16) et `flatShading` |
| Contour noir d'épaisseur constante | coque inversée : faces arrière poussées le long de normales **lissées par position**, en pixels écran, plus fines au loin |
| Liseré clair côté fond | terme de bord dans le shader, seulement du côté de la contre-lumière |
| Yeux « dessinés » sur une tête 3D | visage peint sur une toile 2D à chaque image, projetée à plat sur la sphère |
| Mèches de cheveux | rubans en losange effilés, facettés ; pour un fantôme, recalculés selon la gravité |
| Monstre inquiétant | orbites et bouche creusées par fonction, dents en 3D posées sur la courbe des lèvres, pupilles minuscules |
| Profondeur | décor rendu seul et flouté, personnages nets par-dessus, en gros plan seulement |
| Une couleur par lieu | froid (bleu-vert + lanterne rouge), danger (rouge), apaisé (doré) |
| Sous-titres | Montserrat 800, gros contour noir, mot clé rouge ; italique = narrateur, droit = dialogue |
| Rythme | un plan toutes les 1,4 à 2,3 s ; personnages posés à 15 images/s, caméra continue |

Structure : le monstre et sa règle en image 1, héros blasé occupé à une tâche banale, réponse absurde mais logique, monstre qui « bugue », monstre employé, dernier gag.

Pièges rencontrés : crâne ou col qui traverse le visage et cache les pupilles (bouche ouverte = menton plus bas : avancer la tête) ; plafond qui met tout dans l'ombre (`castShadow` coupé) ; en 9:16 à 37°, deux personnages côte à côte demandent 3,7 à 4,3 m de recul ; robinet et accessoires devant l'action.

À ne pas reprendre : son héros, ses noms, ses phrases, sa barre de vie de jeu de combat.

### Héroïne insolente et jeu des visages (épisode 2, « Deux minutes »)

L'insolence tient au contraste : le monstre fait trop, l'héroïne fait le minimum.

| Levier | Réglage |
|---|---|
| Elle ne regarde pas | yeux sur le téléphone, un doigt levé vers le monstre ; quand elle le regarde enfin, elle le toise de haut en bas (0,35 s) |
| Asymétrie | une paupière plus basse, un sourcil haut, un coin de bouche (`l2`, `s2`, `coin`) ; un visage symétrique paraît sage |
| Gestes d'une main | attendre, éventer l'odeur, lancer un bonbon, menton sur le poing : jamais les deux mains, jamais debout |
| Réplique | cinq mots au plus, et un temps mort de 0,8 à 1,6 s avant la chute |
| Un témoin | le chat, aussi blasé qu'elle, réagit à sa place |
| Le monstre a des sentiments | pupille qui passe de 0,013 à 0,036, sourcils qui montent, bouche fermée qui tremble : c'est sa vexation qui fait rire |
| L'humiliation est utile | son pouvoir devient un objet ménager (étendoir, perche à selfie) |
| Fil entre épisodes | l'ancien monstre au fond de la photo, avec son obsession (« neuf… chaussettes ») |

Image : liseré chaud au passage ombre/lumière, bande de reflet sur les cheveux (`reflet`), retard de 0,12 s du bandana sur la tête (`lag`), rayon de lune et poussière, deux mondes de couleur par plan (bleu nuit et papier orangé). Attention à la surexposition : lumière principale sous 2,0 avec ces ambiances.

## C undecies. COLOSSE : monde gigantesque et caméra qui plonge (relevé du 27/12/2026)

Référence fournie par l'utilisateur : 332 s, 576×1024, 30 i/s. Ville bâtie sur une porte géante au-dessus des nuages. On reprend la grammaire, jamais le héros, la porte, les huissiers ni les phrases.

| Point | Mesure ou relevé |
|---|---|
| Montage | 162 coupes ; plan médian **1,77 s** (80 % entre 0,93 et 3,4 s) |
| Son | −14,6 LUFS, LRA 6,7 |
| Caméra | elle ne s'arrête jamais : plongée, suivi, panoramique filé avec fort flou de mouvement |
| Échelle | un humain minuscule et une chose démesurée dans le même cadre, un plan sur trois |
| Couleur | une palette par lieu (bleu et or, rose, nuit de lune, couchant, fond marin) |
| Texte | Poppins blanc, 2 à 5 mots, ombre noire douce, vers 60 à 68 % de la hauteur |
| Écriture | règle en une phrase, gags secondaires très forts, accident, course, prix à payer |

### Ce que j'en ai tiré (« Chut », `blender/chut.py`, 29,2 s, 18 plans)

- **Le monde est l'idée** : une ville sur le visage d'un géant endormi. L'image 1 la montre de trop près pour qu'on comprenne ; le recul de 1,3 s la révèle.
- **Un objet qui contredit le monde** : un réveil dans une ville où tout le monde chuchote. Le spectateur devine l'accident avant le héros.
- **Le volume raconte** : pizzicati à peine audibles, taikos pendant la chute, sonnerie saturée, puis 0,6 s de presque rien avant l'œil.
- **Une palette par acte** : turquoise et or, froid figé pendant le silence, rouge au réveil, violet pour la chute.
- **Course en 7 plans de 0,9 à 1,6 s**, sans texte pendant la chute.
- **Fin qui agrandit encore** : d'autres géants ouvrent les yeux.

| Effet | Recette |
|---|---|
| Colosse détaillé et rapide | visage écrit comme une fonction `surface(angle, hauteur)` ; tout ce qui s'y accroche se pose avec `pose_sur` |
| Veines d'or | Voronoï déformé, bord mince, métal ; la même veine devient émissive au réveil (`eveil`) |
| Œil géant | iris procédural, pupille animée, paupières en calottes à bord d'amande, cils en cônes courbes assez gros pour s'y suspendre |
| Plan final à deux échelles | caméra de profil : la paupière, la ville et le héros à gauche, les autres géants étagés à droite (le plus lointain le plus grand), yeux qui s'ouvrent l'un après l'autre. Un premier contrechamp de dos ne montrait qu'une masse sombre |
| Forêt en cheveux | érables instanciés sur le crâne et les sourcils : l'échelle se lit sans chiffre |

Pièges : débris trop près de la caméra (ils masquent le sujet) ; géant trop proche et trop grand dans le contrechamp (on ne lit plus un visage) ; émission forte d'un grand iris qui brûle toute l'image ; deux processus à deux fils ne vont pas deux fois plus vite qu'un seul : compter 5 à 6 s par image à 612×1088 avec deux processus, FILS=4 et ECH=3.

### Personnages v2 : ce qui les fait passer de « jouet lisse » à « film » (`blender/matieres.py`, `costumes.py`, `planches.py`)

- **Matière lisible à la distance du plan.** Maille tricotée en relief, chevron, rayures, velours côtelé, cuir, bois peint écaillé : le motif est assez gros pour se voir sur un téléphone. Un tissu uni paraît plastique.
- **Tout est cousu.** Points de couture en vraies petites géométries claires, pièces rapiécées, liserés, boutons, boucles, brandebourgs. Compter 6 à 10 détails par personnage, chacun raconte son métier (lettres dans la sacoche, aiguilles d'horloge dans le chignon).
- **Trois couleurs fortes par personnage**, dont une rappelée chez l'autre (le rouge : écharpe, pompon, réveil, nœud papillon).
- **Visage** `fin=1` : iris rayonné, trait de cils effilé, petit nez en volume, joues roses, taches de rousseur. Ne pas cacher un œil derrière une main.
- **Lumière** : soleil rasant chaud + ombres de feuillage projetées sur le mur ; fond bleu-vert usé contre costume moutarde.
- **Un accessoire tenu doit toucher les mains** : le placer dans le repère du personnage, puis poser les mains dessus.
- Pièges : polygone extrudé à l'envers = face noire ; semelle plus large que la chaussure = « planche » ; taches de jean trop grandes.

Images de contrôle : `python planches.py <livreur|horlogere|duo> sortie.png 1080 1920 56`.

### Style MIDI : aventure à épisodes avec voix (`blender/aiguille.py`)

- **Voix d'abord.** Prises découpées et posées sur une grille (`aiguille_texte.py`) ; 60 s de voix sur 88 s, jamais plus de 2 s de silence hors choc.
- **Structure** : accroche muette de 0,7 s puis arrêt net ; règle ; manque du héros ; promesse ; montée ; monstre ; combat de 10 s sur le « drop » ; blague ; révélation ; l'objet de la victoire est la faute ; coupe.
- **Trois lumières au moins** (ville claire, combat cuivre et acier, révélation violet et or). Un combat tout en orange paraît plat : rééquilibrer le bleu au montage.
- **Coup final** : 0,36 s de vide sonore, 3 images d'encre noir et blanc, un trait de lame, puis 1,1 s de silence avant l'explosion.
- **Musique** : choisir le point du morceau qui doit tomber sur l'image, puis en déduire le départ. Baisse de 13 dB sous la voix, bruitages de 7 dB. Contrôle : transcrire le mix final ; toute réplique mal transcrite est à dégager.
- Pièges : objet de décor au ras de la caméra (lanterne) ; objet tenu devant le visage ; héros à contre-jour dans l'image 1 ; paupière du géant trop fermée.

#### Version 2 : ce que le retour « pas assez dynamique » a appris

- **Ouverture** : 0,5 à 1 s par plan pendant 10 s, et chaque coupe change à la fois de lieu, d'échelle, de couleur et d'idée. Un même décor sous dix cadrages reste perçu comme lent.
- **Image 1 = une menace avec un visage.** Un monstre vu de face doit montrer ses yeux : les sortir du crâne, vers l'avant, pencher le museau vers le bas, et vérifier la vignette à 300 px.
- **Visage dessiné** (`toon=1` dans `visage.py`) : gros blanc cerné de noir, petite pupille, paupière plate, pas de nez. Costume en trois aplats francs.
- **Coupe filée** (`FILE` dans le montage) : dernière image et deux premières images étirées dans le même sens, plus un éclair et une secousse. Réservé à une coupe sur deux environ.
- **La musique commande** : le vide du morceau tombe sur l'arrêt du temps, son « drop » sur le plan suivant ; second « drop » sur la charge, troisième sur la révélation.
- Accélérer un ancien plan sans le réécrire : table `RAL` (facteur, décalage).
- Piège : une remise à zéro générale des objets déplace aussi les enfants (mâchoire, aiguilles) ; les repositionner à chaque pose.

### Son de la référence COLOSSE

Relevé complet, bibliothèque nommée et règles de montage : `studio/sons.xlsx` (code : `studio/audio/pack/`). Toujours choisir les bruitages par leur nom dans ce tableur.

## D. L'emballage

Plusieurs des vidéos TikTok les plus vues ne montrent pas le film plein cadre : elles **filment un ordinateur portable dans le noir** où il joue, avec une phrase fixe en haut (« Entirely claude made btw », « Et tout ça avec Claude », « Client paid 6000$ »). Observé chez 8 comptes : @_rx1_18 (768 k), @willll.ia (507 k), @itskeo5 (1,06 M), @motionlovee (829 k), @rikibosso (668 k), @webloved (3,35 M), @overlocked.hq (546 k), @damianodesu (608 k). Hypothèse, non prouvée : la preuve « c'est réel, sur mon bureau » compte autant que l'animation. Coût : un téléphone, une pièce sombre. Ne pas afficher de gain ou de vues inventés.

## Reproduire sans copier

Se reprend librement : rythme, grille, courbe, type de cadrage, idée de transition. Ne se reprend pas : personnage, logo, texte, musique, capture d'images. Un film « dans le style » d'une marque se publie comme parodie ou exercice, jamais comme publicité officielle.
