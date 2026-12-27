# Studio : histoires courtes verticales

Trois films, trois styles, un même moteur image par image (1080×1920). Le décor, les personnages et la caméra sont du code ; la voix est faite en premier et fixe les coupes.

| Film | Style | Fichier |
|---|---|---|
| Ombre | « Dans cette ville… », 3D, sous-titre jaune | `films/ombre.js` |
| Cent | Conte sombre 3D, visages manga, ouverture tournante | `films/cent.js` |
| Ankou | Horreur folklorique 2D, fiche d'archive, karaoké | `films/ankou.js` |

Deux autres moteurs, sans voix ni son (image et sous-titres seulement) :

| Film | Style | Fichier |
|---|---|---|
| Un point | Démonstration de motion design, 15 scènes, 60 i/s | `../motion/scenes/un-point.mjs` |
| Plus près | Zoom infini en boucle, conte sombre | `../motion/scenes/plus-pres.mjs` |
| Ombre, version Blender | « Dans cette ville… » en Cycles | `../blender/ombre.py` |

La méthode complète est dans `../.claude/skills/motion-viral/SKILL.md`.

## Refaire un film

Prérequis : Node 22, ffmpeg, Playwright avec Chromium, Python avec numpy, accès à l'API ElevenLabs. Depuis `studio/`, après `npm install` :

1. Écrire `histoires/<nom>/script.txt`, puis `python audio/voix.py <nom> <voix> <modele> <tempo>` et `python audio/pauses.py <nom>` (pauses décrites dans `rythme.json`).
2. Écrire les plans dans `films/<nom>.js`. `m(i)` donne l'instant du mot n° i : chaque coupe s'y accroche.
3. Contrôler : `node moteur/rendu.mjs <nom> planche plans planche.jpg`.
4. Rendre : `node moteur/rendu.mjs <nom> video 30 sorties/_<nom>.mp4` (deux derniers arguments facultatifs : début et fin, pour découper le travail).
5. Mixer : `node moteur/rendu.mjs <nom> plans`, puis `python audio/mix.py <nom>` (bruitages listés dans `histoires/<nom>/sons.py`).
6. Assembler et vérifier : `./assembler.sh <nom> sorties/_<nom>.mp4`, puis `python controle/qa.py sorties/<nom>.mp4 <nom>`.

Temps de rendu mesuré sans carte graphique (4 cœurs) : environ 2 s par image en 3D, 0,2 s en 2D. Une carte graphique devrait réduire fortement ce temps (non testé ici).

## « Les dessins de Lou » (horreur, 3D + crayon, 43 s, 24 i/s, sans son)

```bash
cd motion && npm install
node scenes/lou-textures.mjs /tmp/lou/tx                          # feuilles, poses du monstre, papier peint, téléphone
cd ../blender
export TEXT=/tmp/lou/tx STUDIO_TMP=/tmp/lou LARG=900 HAUT=1600 ECH=4
python dessins.py essai p3:.9 p7:.6                               # images d'essai
python dessins.py trace                                           # position des feuilles à l'écran, pour les plongées
python dessins.py rendu                                           # 606 images, reprise automatique
cd ../motion && LOU=/tmp/lou/im node rendu.mjs scenes/lou.mjs ../studio/sorties/les_dessins_de_lou.mp4 24 1 3
```

## « La vitrine n° 5 » (68 s, 35 plans, avec son)

Épisode 2 : l'umibōzu. Le premier film du musée avec des extérieurs : port en pente, mer animée, géant, aube.

```bash
export STUDIO_TMP=/chemin/de/travail; cd blender
python port.py dossier large rue aube                # vues d'essai du décor
python vitrine5.py temps                             # durées, sous-titres et sons -> v5.json
python vitrine5.py essai surgit:0,.5 dessous:.8      # essais
python vitrine5.py rendu [plans]                     # 1638 images 720x1280, reprenable ; deux moitiés en parallèle avec FILS=2
python montage5.py $STUDIO_TMP/v5 $STUDIO_TMP/v5.json $STUDIO_TMP/maitre5.mp4
python ../studio/audio/vitrine5.py $STUDIO_TMP/v5.json $STUDIO_TMP/son.wav
../motion/livrer.sh $STUDIO_TMP/maitre5.mp4 ../studio/sorties/vitrine5.mp4 $STUDIO_TMP/son.wav
```

Bruitages communs aux deux épisodes : `studio/audio/bruitages.py`.

## « La vitrine n° 7 » (72 s, 42 plans, avec son)

Un gardien débutant, sept monstres, une consigne : surveiller la tête, pas le corps.

```bash
cd blender && pip install bpy numpy scipy opencv-python skia-python fonttools
export STUDIO_TMP=/tmp/v7
python vitrine7.py temps                              # durées, sous-titres et sons -> v7.json
python vitrine7.py essai crochet:0,.5,.95 kappa2:.4   # essais (LARG, HAUT, ECH pour la taille et la finesse)
ECH=3 python vitrine7.py rendu                        # 1728 images 720x1280, reprenable
python montage7.py $STUDIO_TMP/v7 $STUDIO_TMP/v7.json $STUDIO_TMP/maitre.mp4
python ../studio/audio/vitrine7.py $STUDIO_TMP/v7.json $STUDIO_TMP/son.wav
../motion/livrer.sh $STUDIO_TMP/maitre.mp4 ../studio/sorties/vitrine7.mp4 $STUDIO_TMP/son.wav
```

## « Gashadokuro » (34 s, légende japonaise, avec son)

```bash
cd blender                                                        # STUDIO_TMP : dossier de travail
STUDIO_TMP=/tmp/gasha python gashadokuro.py essai p1:.1 p6:.9     # essais basse définition (hd = taille réelle)
STUDIO_TMP=/tmp/gasha python gashadokuro.py rendu                 # 539 images 1080x1920, reprenable
STUDIO_TMP=/tmp/gasha python estampe.py rendu                     # 97 images encrées, 12 i/s
cd ../motion
GASHA=/tmp/gasha/im ESTAMPE=/tmp/gasha/est node rendu.mjs scenes/gashadokuro.mjs /tmp/gasha/maitre.mp4 24 1 3
python ../studio/audio/gashadokuro.py /tmp/gasha/son.wav
./livrer.sh /tmp/gasha/maitre.mp4 ../studio/sorties/gashadokuro.mp4 /tmp/gasha/son.wav
```

En plus des paquets habituels : `scikit-image`, et la police système `fonts-ipafont-gothic` pour les kanas.
Le son est calculé (numpy) : ni voix, ni échantillon, ni ElevenLabs. Tous les claquements sont dans `motion/scenes/gasha-temps.json`.

## « La corde » (37 s) et « La case 24 » (33 s, boucle) : 24 i/s, sans son

```bash
cd motion
node scenes/corde-textures.mjs /tmp/corde/tx
node scenes/case-textures.mjs /tmp/case/tx
cd ../blender
export LARG=900 HAUT=1600 ECH=4
STUDIO_TMP=/tmp/corde TEXT=/tmp/corde/tx python corde.py rendu                 # reprenable
STUDIO_TMP=/tmp/case TEXT=/tmp/case/tx python case24.py rendu 0 0.05           # image 0 seule
ffmpeg -i /tmp/case/im/0000.png -vf scale=1080:1920 /tmp/case/tx/boucle.png    # collée dans le dernier plan
STUDIO_TMP=/tmp/case TEXT=/tmp/case/tx python case24.py trace
BOUCLE=1 STUDIO_TMP=/tmp/case TEXT=/tmp/case/tx python case24.py rendu
cd ../motion
CORDE=/tmp/corde/im node rendu.mjs scenes/corde.mjs ../studio/sorties/la_corde.mp4 24 1 3
CASE=/tmp/case/im node rendu.mjs scenes/case24.mjs ../studio/sorties/la_case_24.mp4 24 1 3
```

## « Dans mon immeuble », épisode 1 : La dame du troisième (130 s, 38 plans, avec son)

Marionnettes de laine image par image, un étage par monstre. Texte à enregistrer et épisodes suivants : `histoires/troisieme/`.

```bash
export STUDIO_TMP=/chemin/de/travail; cd blender
python poupees.py mina.png M ; python immeuble.py c cuisine.png     # personnages et lieux seuls
python troisieme.py temps                            # durées, sous-titres et sons -> i1.json
python troisieme.py essai crie:.2,.6 savait          # essais
FILS=2 python troisieme.py rendu &                   # 1557 poses en 612x1088, reprenable
FILS=2 INV=1 python troisieme.py rendu               # le second processus part de la fin
python montage_immeuble.py $STUDIO_TMP/i1 $STUDIO_TMP/i1.json $STUDIO_TMP/maitre.mp4
python ../studio/audio/troisieme.py $STUDIO_TMP/i1.json $STUDIO_TMP/son.wav
../motion/livrer.sh $STUDIO_TMP/maitre.mp4 ../studio/sorties/troisieme.mp4 $STUDIO_TMP/son.wav
```

## « La dame du troisième », version dessinée (45 s)

```bash
cd studio/dessin
python nuit.py planche.jpg 1.6,5,20,40        # images de contrôle
python nuit.py temps.json && (cd ../audio && python nuit.py ../dessin/temps.json son.wav)
python nuit.py partie.mp4 0,40                # images 0 à 39 ; lancer quatre morceaux en parallèle puis concaténer
```
Python : skia-python, numpy, opencv, scipy. Son entièrement synthétisé.

« L'ombre de maman » : mêmes commandes avec `ombres.py` (dessin et audio). Texte à enregistrer : `histoires/ombre_de_maman/voix.md`.

« Le porteur de lune » : mêmes commandes avec `lune.py`. Publication, voix et suite de la série : `histoires/porteur_de_lune/publication.md`.

## 3D cartoon (« La mauvaise plonge »)

```bash
node moteur/rendu.mjs okiku planche 1.8,4,6.5 planche.jpg 3 620   # planche de contrôle
node moteur/rendu.mjs okiku video 30 segment.mp4 0 3               # un segment, de 0 à 3 s
```

Moteur : `moteur/toon.js`. Personnages et cuisine : `moteur/toon_persos.js`. Plans : `films/okiku.js`. Son : `audio/okiku.py`. Texte : `histoires/okiku/voix.md`. Police Montserrat (licence OFL).

Épisode 2 : `films/deux_minutes.js`, décors et monstre dans `moteur/toon_nuit.js`, son `audio/deux_minutes.py`, texte `histoires/deux_minutes/voix.md`.

## « Chut » (29,2 s, 18 plans, avec son) et le catalogue de styles

Style COLOSSE : une ville sur le visage d'un géant endormi.

```bash
export STUDIO_TMP=/chemin/de/travail LARG=612 HAUT=1088 FILS=4 ECH=3; cd blender
python chut.py temps                                 # durées, sous-titres et sons -> chut.json
python chut.py essai hook:0,.5 oeil:.8               # essais
python chut.py rendu [plans]                         # 876 images, reprenable ; deux listes de plans en parallèle
python montage_chut.py $STUDIO_TMP/ch $STUDIO_TMP/chut.json $STUDIO_TMP/maitre.mp4
python ../studio/audio/chut.py $STUDIO_TMP/chut.json $STUDIO_TMP/son.wav
```

`styles.xlsx` : tous les styles, chacun avec un nom à donner pour le commander. Source : `catalogue/styles.py`, puis `cd catalogue && python tableur.py ../styles.xlsx`.

## « Sans aiguilles » (81,6 s, 65 plans, avec voix)

Style MIDI : Félix, livreur sans magie, est le seul à bouger dans une ville où il est toujours 11 h 59.

```bash
export STUDIO_TMP=/chemin/de/travail LARG=576 HAUT=1024 FILS=2 ECH=3 LEVRES=/chemin/levres.npy; cd blender
python aiguille.py essai croissant:.5 oeil:.9         # essais -> $STUDIO_TMP/aie
python aiguille.py rendu                              # 1 958 images, reprenable ; SENS=-1 pour un second processus qui part de la fin
python montage_aiguille.py $STUDIO_TMP/ai maitre.mp4  # DEB= et FIN= pour monter par segments
python ../studio/audio/aiguille.py <prises> <musique A> <musique B> son.wav     # '-' '-' : version sans musique
```

Plans de l'ouverture et nouveaux plans : `aiguille_plans2.py` ; personnages, dragon et magie : `toon.py`. `aiguille_texte.py` est la seule grille de temps : plans, répliques et sous-titres. Les prises de voix et les musiques ne sont pas dans le dépôt.

## Bruitages et personnages v2

```bash
cd studio/audio/pack
python synth.py ../../sorties/pack_sfx                                   # 20 effets de cinéma, sans droits de tiers
python capte.py cc0.json /chemin/travail ../../sorties/pack_sfx          # sons CC0 de FSD50K (REFAIRE= / FIXE= pour en changer)
python tableur_sons.py pack.json ../../sons.xlsx ../../sorties/pack_sfx  # le tableur
cd ../../../blender && python planches.py duo sortie.png 1080 1920 56    # livreur, horlogere ou duo
```

`cc0.json` : fiches CC0 extraites des métadonnées de FSD50K. `pack.json` garde le numéro Freesound de chaque son retenu. Les musiques de la référence sont protégées : elles ne sont pas dans le dépôt.
