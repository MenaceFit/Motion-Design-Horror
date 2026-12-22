# Grammaire chiffrée

Mesures faites le 22/12/2026 sur les vidéos téléchargées : détection automatique des coupes à 30 i/s (les transitions continues ne comptent pas comme coupes), moyenne = durée / nombre de plans.

| Vidéo | Genre | Durée | Plan moyen | Images quasi figées |
|---|---|---|---|---|
| MOVE (@matinsenpai) | showreel | 15 s | 1,1 s | 9 % |
| Showreel (@stephanlivera) | showreel | 15 s | 1,25 s | 10 % |
| Reel orange (@leonabboud) | showreel | 15 s | 1,25 s | 14 % |
| Every frame (@ajith_io) | showreel | 15 s | 1,9 s | 15 % |
| @jimstoriez | horreur, blocs | 36 s | 1,1 s | 1 % |
| @storyenblocs | « Dans cette ville » | 165 s | 1,8 s | 1 % |
| @stickman.deadzone | horreur, blocs | 94 s | 1,8 s | 18 % |
| @negu.story | aventure, blocs | 147 s | 2,05 s | 8 % |
| @whatif.sim | tutoriel 3D | 63 s | 2,6 s | 3 % |
| Paradoxe de Zénon (@anxuanng) | zoom infini | 44 s | **aucune coupe** | 3 % |

Lecture : deux recettes opposées fonctionnent, la coupe toutes les 1 à 2 s ou le plan-séquence unique. Entre les deux (plans de 4 à 6 s sans évolution), aucun exemple relevé.

## Structure d'un showreel de 15 s (constante chez les 8 observés)

0 à 2 s : fond noir, un point rebondit, décompte ou construction. À 2 s : **aplat de couleur plein écran + mot énorme**. 2 à 12 s : 5 à 7 scènes, une technique chacune (courbes, métamorphose, motif, particules 3D, données, interface, rafale de mots). 12 à 15 s : signature, nom + serif italique, tenue 1,5 à 2 s.

Habillage permanent : équerres aux coins, code temporel, numéro et nom de scène, barre de progression, mono de 20 à 24 px, opacité 75 %.

## Courbes (fonctions de `moteur.mjs`)

| Usage | Fonction | Durée |
|---|---|---|
| Entrée de texte, carte | `expo` | 0,45 à 0,6 s |
| Sortie | `cubIn` | 0,2 s |
| Changement d'état, caméra | `quintIO`, `expoIO` | 0,35 à 0,85 s |
| Forme qui se pose | `dep(u, 1.2 à 1.7)` | 0,35 s |
| Objet physique, bouton, dents | `ressort(s, 2 à 2.6 Hz, amorti .4 à .55)` | libre |
| Plongée vers la caméra | `expoIn` × 7 à 26 | 0,16 à 0,3 s |

## Transitions

- **Iris** : l'objet principal grossit jusqu'à remplir l'écran ; sa couleur est le fond suivant.
- **Bandes** : 9 bandes horizontales, sens alternés, départs étalés sur 0,16 s, 0,26 s chacune.
- **Rassemblement** : tous les éléments convergent en un point, qui explose dans la couleur suivante.
- **Retournement de carreaux** : échelle horizontale 1 → 0 → 1, retard proportionnel à la distance au centre.
- **Bascule de caméra** : le motif vu de dessus devient un relief 3D (tangage de 90° à 35° en 0,85 s).
- **Clignement** : changer tout pendant les 2 images où l'œil est fermé.
- **Coupe sèche dans la rafale** : un mot, une police, un fond par temps.
- **Avant/après balayé** (phare de @aollivier82) : un faisceau change l'époque du rendu en passant.

## Texte

Arrivée par masque (la lettre monte de derrière une ligne invisible), jamais par simple fondu. Taille : le mot touche presque les deux bords (`ajuste`). Animer la **largeur** de la police (62 à 125) lettre par lettre, en onde. Mots-échos en contour derrière le mot plein. Sous-titres : 84 px, 2 lignes au plus, un seul mot coloré, y ≈ 1470.

## 3D façon conte ou horreur (Blender)

- Soleil bas face caméra (hauteur 0,3 à 0,4) : ombres longues **vers** le spectateur, contours lumineux.
- Sol à rugosité ≈ 0,3 avec vernis 0,5 : reflets de rue mouillée, présents chez @storyenblocs et @negu.story.
- Nuit = bleu ou violet saturé, jamais noir ; fenêtres et lampes orange.
- Caméra à hauteur de buste, 50 à 60°, avancée lente ; gros plan à 30 à 35°, faible profondeur de champ.
- Arêtes biseautées partout : une arête vive ne capte aucune lumière et trahit le rendu « jeu ».
- Menace : silhouette plus grande que les maisons, visible dès l'image 1.
