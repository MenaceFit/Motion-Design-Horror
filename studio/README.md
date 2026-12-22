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
