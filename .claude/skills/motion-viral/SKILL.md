---
name: motion-viral
description: Use when creating, copying the style of, or improving a short motion-design or 3D story video made in code (showreel, kinetic typography, app launch film, data animation, 2D cartoon explainer, Roblox-like horror story, horror mixing 3D and hand-drawn images, Blender film), for TikTok, Reels, Shorts or X. Also when the user shares a viral video and wants the same look, or says a render looks amateur.
---

# Motion design viral, entièrement en code

Refaire la **technique** d'une vidéo (rythme, courbes, lumière, transitions), avec des personnages, textes et marques **à soi**. Jamais les images, le logo ou le personnage d'un autre.

## Choisir le moteur

| Rendu voulu | Outil | Départ |
|---|---|---|
| Typo, formes, interface, données, dessin animé, particules, 3D stylisée | `motion/` (canvas Node, 60 i/s) | copier une scène de `motion/scenes/un-point.mjs` |
| Zoom infini, boucle parfaite | `motion/` | copier `motion/scenes/plus-pres.mjs` (portails et niveaux) |
| Horreur mêlant 3D et dessin | Blender pour le lieu, `crayon.mjs` pour les dessins, montage dans `motion/` | `blender/dessins.py` + `motion/scenes/lou.mjs` |
| Maquette en papier, calendrier, boucle par mise en abyme | Blender + couches PNG | `blender/case24.py` + `motion/scenes/case24.mjs` |
| Conte tendre et noir, marionnettes de laine image par image | Blender, poses reconstruites à chaque image | `blender/poupees.py`, `immeuble.py`, `troisieme.py` + `montage_immeuble.py` |
| Eau noire, descente, échelle géante | Blender + coupe 2D | `blender/corde.py` + `motion/scenes/corde.mjs` |
| **Histoire à personnages, un gag par plan (style cityofmoussa) : à choisir par défaut pour un récit** | Blender, visages dessinés image par image | `blender/heros.py` (personnages), `blender/visage.py` (expressions), `blender/musee.py` (décor), `blender/vitrine7.py` (tableau de plans), `blender/montage7.py`, `studio/audio/vitrine7.py` |
| **Même récit, avec extérieurs épiques, mer, ciel et monstre géant : niveau visuel de référence** | Blender | `blender/port.py` (mer, nuages, ville, géant) + `blender/vitrine5.py` (plans) + `blender/montage5.py` ; `references/styles.md`, C sexies |
| Monstre, os, créature en 3D ; estampe japonaise animée ; bande-son synthétisée | Blender + 2D + numpy | `blender/gashadokuro.py`, `blender/estampe.py`, `motion/scenes/gashadokuro.mjs`, `studio/audio/gashadokuro.py` |
| **3D cartoon à contours noirs, monstre et héros blasé** (style @horrorchoice5) | `studio/moteur/toon.js` (three.js) + `toon_persos.js` | copier `studio/films/deux_minutes.js` (le plus abouti) ou `okiku.js` ; recettes : `references/styles.md`, C decies |
| Monde gigantesque, caméra qui plonge, course (style COLOSSE) | `blender/`, montage `montage_chut.py` | `blender/chut.py` + `blender/colosse.py` |
| Personnages en blocs, décors, lumière réaliste | `blender/` (Cycles) | `blender/ombre.py` et ses décors |
| Conte dessiné, personnages peints, émotion, horreur douce | Python + Skia, `studio/dessin/` | `encre.py` (outils), `gens.py` (personnages), `nuit.py`, `ombres.py`, `lune.py` (films ; émotion et grand spectacle : `references/styles.md`, C octies et nonies) |
| Un objet réaliste dans un film 2D (chrome, verre) | Blender à fond transparent, incrusté | `blender/chrome.py` + `prepare()` dans `un-point.mjs` |

## Noms de styles

L'utilisateur commande par nom (« 30 s en COLOSSE, recette RÉVEIL »). La liste fait foi dans `studio/catalogue/styles.py` : nom, rythme, palette, fichiers, limites. Lire la ligne avant de commencer. Nouveau style : ajouter une ligne et une vignette, puis `cd studio/catalogue && python tableur.py ../styles.xlsx`.

## Méthode

1. **Disséquer la référence.** Planche de 30 images sur toute la durée, puis une seconde planche serrée (1 s) sur chaque transition. Noter : durée des plans, palette, police, ce qui reste d'un plan à l'autre, ce que montre l'image 1. Voir `references/styles.md`.
2. **Pour une histoire : la règle et l'objet d'abord.** Une règle impossible en une phrase, et un objet montré tôt qui change de sens à la fin (`references/styles.md`, C sexies).
3. **Une idée en une phrase, un fil conducteur.** Un élément survit à chaque coupe (un point, une couleur, un objet). Sans lui, un showreel n'est qu'une suite d'effets.
4. **Grille de temps d'abord.** Sans voix : 120 BPM, un temps = 0,5 s, toutes les coupes sur un temps. Avec voix : la voix en premier, chaque coupe sur un mot.
5. **Écrire chaque scène comme une fonction pure `s(t)`**, sans état : n'importe quelle image se recalcule seule, donc en parallèle et avec un vrai flou de mouvement.
6. **Planche, regarder, corriger, recommencer**, avant tout rendu long. Pour un film à plans : début, milieu et fin de **chaque** plan en miniature (216×384), et le premier plan en taille réelle.
7. **Rendre** en segments reprenables (la machine peut redémarrer), puis `controle.py`.

## Règles qui font la différence

- Jamais de mouvement linéaire. Entrée `expo` 0,4 à 0,6 s ; sortie `cubIn` 0,2 s ; objet « vivant » : `ressort`.
- Rien ne s'arrête jamais tout à fait : dérive lente, respiration, zoom de 2 à 5 %.
- Décaler : 0,04 s entre lettres, 0,07 s entre mots, 0,0004 s par pixel de distance au centre pour une grille.
- Flou de mouvement 180° partout : 8 à 12 sous-images. C'est ce qui sépare le plus un rendu amateur d'un rendu pro.
- Trois couleurs + noir + crème par film. Une seule couleur vive par plan ; un aplat plein écran différent à chaque changement.
- Deux polices : une grotesque variable énorme (largeur et graisse animées) et une serif italique fine. Une mono minuscule pour les repères.
- L'image 1 promet déjà quelque chose. En horreur : la menace est visible dès la première seconde (crochets mesurés : `references/styles.md`, C ter).
- Zone utile TikTok : rien d'important sous y = 1600 ni dans les 120 px de droite.

Valeurs détaillées, transitions, lumière 3D : `references/grammaire.md`.

## Commandes

```bash
cd motion && npm install
node rendu.mjs scenes/un-point.mjs planche.jpg 0.5,1.9,4.6      # planche de contrôle
node rendu.mjs scenes/un-point.mjs image.png 12.4               # une image, taille réelle
node rendu.mjs scenes/un-point.mjs sorties/film.mp4 60 12 3     # i/s, sous-images, processus
python controle.py sorties/film.mp4 60 35                       # i/s et durée attendues
```

## Erreurs fréquentes

| Symptôme | Cause | Remède |
|---|---|---|
| Aspect « diaporama » | éléments qui apparaissent en fondu, puis restent figés | masque + montée, dérive continue |
| Dédoublement visible | trop peu de sous-images sur un mouvement rapide | 12 sous-images, ou raccourcir le mouvement |
| Deux objets superposés en transparence | fondu entre deux états | changer d'état pendant un clignement, un choc ou un cache |
| 3D délavée | brume dense + ciel pâle | brume ≤ 1 %/m après 20 m, ciel saturé, sol à rugosité 0,3 |
| Métal noir | rien à refléter | dégradé d'environnement contrasté + bandes lumineuses |
| Lettre remplacée par un vide | glyphe absent (… Œ) | l'ajouter à `CAR` dans `glyphes.py` |
| Rendu 3D trop lent | trop d'échantillons | 4 échantillons + débruitage à 900×1600 : même aspect que 8, deux fois plus vite |
| Surface en mouvement devenue aplat (vague, bloc) | silhouette sans détail ni repère | la remplacer par une forme lisible en 0,3 s (œil, main, visage) et vérifier en taille réelle avant le rendu long |
| Monstre caché par un élément du décor | cadrage jugé sur la maquette, pas sur l'image 1 | regarder l'image 1 en taille réelle : visage du monstre dégagé, yeux allumés |
| Dents, gouttes ou maillage noirs | maillage créé hors `Bati` : il manque l'attribut de sommet `v` que lit `mat()` | ajouter l'attribut `v` rempli de 1 |
| Empreintes qui se dressent sur une pente | rotation X appliquée avant Z : à 180° le signe de la pente s'inverse | inverser le signe quand l'objet est tourné de 180° |
| Extérieur triste, tout gris | halo large du ciel trop fort | halo large ≤ .08, ciel plus saturé, étoiles ×3 |
| Cri du monstre illisible parmi les sous-titres | même style pour tous | lettres énormes, rouges, tremblantes, pour lui seul |
| Rendu long perdu | processus coupé | un fichier par image ou par segment, reprise automatique |
| Un récit laisse froid malgré un beau rendu | pas de visage, plans de 5 s, décor vide, une seule ambiance | héros expressif, 1,5 à 2 s par plan, une idée par plan, script de couleur (`references/styles.md`, C quinquies) |
| Visage figé sur l'expression du plan précédent, ou visage d'un autre personnage | Cycles garde en mémoire une image modifiée | un fichier image par expression, jamais de pixels réécrits (`Heros.peint`) |
| Courbe noire (cou, câble) | matériau lisant une couleur de sommet absente des courbes | matériau simple dédié (`chair()` dans `vitrine7.py`) |
| Miroir inattendu devant le sujet | vitre vue en incidence rasante | masquer la porte vitrée pour ce plan |
| Membre long qui ressemble à un moignon | il s'éloigne dans l'axe de la caméra | lui faire traverser le champ, en S |

Ne pas dire « fini » sans avoir regardé la planche du **fichier final** et lancé `controle.py`.
