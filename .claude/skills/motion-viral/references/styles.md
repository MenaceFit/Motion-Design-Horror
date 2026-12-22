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
| Horreur en huis clos | @jimstoriez | 4,2 M | 36 s, une pièce, un message, chute au dernier plan, coupe avant la réponse | Décors à faire |
| Récit à choix, partie 2 | @stickman.deadzone | 1,7 M | carton final : deux boutons, « les commentaires décident » | À faire |
| Drame sombre | @negu.story | 1,05 M | pluie, contre-jour rouge, yeux lumineux | À faire |
| Dessin animé en coupe | @kemal.hibatullah (reproduit un format annoncé à 16 M) | 1,4 M | contour brun épais, sol en coupe, étiquette « Jour N » ; `s11` | Fait |
| Et si… en 3D | @whatif.sim ; You Built It (58,6 M cumulés selon Subclip) | 2,2 M | question, personnage + mascotte, chiffres affichés | À faire |
| Zoom infini | Zénon (@anxuanng) | 24 M | niveaux emboîtés autour d'un seul point fixe ; `scenes/plus-pres.mjs`, voir plus bas | Fait |
| Même sujet, époques différentes | Phare (@aollivier82) | 637 k | un cadrage fixe, balayage qui change le rendu (fil de fer, pixel, faible polygone, réaliste) | À faire |
| Clip illustré trame | @donaldjewkes | 3,4 M | 4 encres, trame, grain papier, paroles soulignées | À faire |
| Collage d'archives | @brivael | 637 k | papier, portraits détourés, tampons rouges | À faire |

### Zoom infini : ce qui le fait marcher

- Le portail suivant est centré sur **le même point fixe** à tous les niveaux : sinon la caméra change de direction à chaque passage et la coupe se sent.
- Zoom exponentiel (`Z ** -u`), vitesse presque constante, avec une légère retenue à l'arrivée de chaque niveau.
- Dessiner 5 niveaux à la fois (un derrière, quatre devant) : avec moins, un portail lointain apparaît noir.
- Le niveau suivant doit **déjà être le décor** du précédent (la façade est la maison de la ville), pas une image collée.
- Boucle : le dernier niveau est le premier. Tout mouvement ambiant (neige, regard) a une période qui divise la durée du film.
- Au second passage, changer un détail (ici l'enfant lève les yeux et sourit) : c'est la chute, et la raison de revoir.

## D. L'emballage

Plusieurs des vidéos TikTok les plus vues ne montrent pas le film plein cadre : elles **filment un ordinateur portable dans le noir** où il joue, avec une phrase fixe en haut (« Entirely claude made btw », « Et tout ça avec Claude », « Client paid 6000$ »). Observé chez 8 comptes : @_rx1_18 (768 k), @willll.ia (507 k), @itskeo5 (1,06 M), @motionlovee (829 k), @rikibosso (668 k), @webloved (3,35 M), @overlocked.hq (546 k), @damianodesu (608 k). Hypothèse, non prouvée : la preuve « c'est réel, sur mon bureau » compte autant que l'animation. Coût : un téléphone, une pièce sombre. Ne pas afficher de gain ou de vues inventés.

## Reproduire sans copier

Se reprend librement : rythme, grille, courbe, type de cadrage, idée de transition. Ne se reprend pas : personnage, logo, texte, musique, capture d'images. Un film « dans le style » d'une marque se publie comme parodie ou exercice, jamais comme publicité officielle.
