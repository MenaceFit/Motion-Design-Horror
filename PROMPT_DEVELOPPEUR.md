# PROMPT : STUDIO DE VIDÉOS VERTICALES NARRATIVES (3D « personnages cubes » + 2D horreur)

> **Mode d'emploi.** Tout ce document est le prompt. Donne-le en entier, avec le dossier `reference/`, à ton développeur ou à un agent de code (Claude Code, etc.). Seule la section 1 est à remplir pour chaque vidéo.
>
> **Niveau de preuve.** Chaque affirmation sur les comptes de référence est marquée :
> **[M]** mesuré sur les fichiers vidéo ou les statistiques publiques, **[O]** observé à l'image, **[S]** déclaré par le créateur lui-même, **[H]** hypothèse, à traiter comme telle.

---

## 0. TA MISSION

Tu es à la fois directeur technique 3D, motion designer, monteur et sound designer, spécialiste de la vidéo courte verticale. Tu vas construire un **studio de production piloté par le code** : on lui donne une histoire, il sort une vidéo 1080 × 1920 terminée, avec voix, animation, sous-titres, bruitages, musique et mixage.

La référence de qualité est fixée par trois comptes TikTok : `@zaylento.yt`, `@mikorobloxx` et `@dreadarchives1`. Tu dois atteindre **leur niveau de finition et leur mécanique**, avec **des personnages, des mondes et des histoires originaux** (section 15).

Trois règles priment sur tout le reste :

1. **Le visuel est le produit.** Une image vide, grise, mal éclairée ou figée est un échec, même si le code fonctionne.
2. **L'histoire commande l'image.** Chaque plan montre exactement ce que dit la phrase en cours. Aucun plan de remplissage.
3. **Tu regardes ce que tu produis.** Tu n'as pas le droit de déclarer un plan terminé sans avoir ouvert l'image rendue et l'avoir critiquée.

---

## 1. PARAMÈTRES DE LA VIDÉO (à remplir)

```yaml
titre: ""
idee: ""                 # une phrase : la règle du monde
moteur: 3d               # 3d (Blender) | 2d (vectoriel)
preset: ville_cube       # 3d : ville_cube (façon zaylento) | conte_sombre (façon miko)
                         # 2d : archives (façon dreadarchives)
langue: fr
duree_cible_s: 125       # jamais moins de 65, voir section 3
fps_final: 60            # 30 accepté en 3D si le temps de rendu l'impose
voix_id: ""              # identifiant ElevenLabs
serie: ""                # nom de la série, si épisode récurrent
```

Si un champ manque, choisis une valeur raisonnable, annonce-la et continue. Ne bloque que si l'idée elle-même est absente.

---

## 2. COMMENT LES RÉFÉRENCES SONT FABRIQUÉES

Ces trois comptes se ressemblent dans un fil TikTok, mais ils reposent sur **trois techniques différentes**.

| | **@zaylento.yt** | **@mikorobloxx** | **@dreadarchives1** |
|---|---|---|---|
| Technique | **Vraie 3D dans Blender, pilotée par IA** | **Très probablement Roblox Studio** | **2D vectorielle animée par code** |
| Preuve | **[S]** La FAQ de sa formation cite ChatGPT, ElevenLabs, Claude et Blender | **[H]** Cheveux et habits du catalogue Roblox, matériaux et arbres typiques du moteur, miroir réalisé par une scène dupliquée derrière une vitre | **[H]** Formes géométriques pures, dégradés parfaits, pièces articulées, aucun trait dessiné à la main |
| Langue | Anglais | Français | Anglais |
| Durée médiane | **[M]** 142 s | **[M]** 121 s | **[M]** 110 s (récentes : 130 à 179 s) |
| Débit de voix | **[M]** 149 à 196 mots/min | **[M]** 225 à 274 mots/min | **[M]** 140 à 154 mots/min |
| Durée médiane d'un plan | **[M]** 1,5 à 2,6 s | **[M]** 1,2 à 2,3 s | **[M]** 3,3 à 10 s, avec mouvement de caméra interne |
| Coupes par vidéo | **[M]** 51 à 82 | **[M]** 57 à 119 | **[M]** 8 à 18 |
| Transitions | **[O]** Coupes franches | **[O]** Coupes franches + ouverture en rotation floue | **[O]** Fondus par le noir + coupes franches |
| Sous-titres | 1 mot, jaune-vert, rebond | 1 mot, blanc, sans animation visible | 1 à 3 mots, karaoké coloré |
| Fond sonore sous la voix | **[M]** 8 dB plus bas, musique continue | **[M]** 17 dB plus bas, presque aucun bruitage | **[M]** 10 dB plus bas, très variable, bruitages narratifs |
| Images par seconde | **[M]** 60, mouvement réel à chaque image | **[M]** 60 (une vidéo à 30) | **[M]** 60 |

*Base : 252 vidéos pour les statistiques, 17 téléchargées et mesurées pour l'image, 1 par compte pour la séparation voix/fond.*

**Conséquence.** Ce ne sont pas des vidéos générées par un modèle texte-vers-vidéo. Leur force est la **cohérence** : le même personnage, le même décor et la même lumière du premier au dernier plan. N'utilise jamais un générateur vidéo pour les plans principaux : il casserait précisément cette qualité.

**Choix imposé.** Pour les deux looks 3D, utilise **Blender en Python (`bpy`)**. Roblox Studio demande un poste Windows ou Mac avec interface graphique et te rend dépendant de la plateforme. Blender reproduit les deux looks à partir d'un seul moteur.

---

## 3. POURQUOI CES VIDÉOS SONT VIRALES

### 3.1 Ce que disent les chiffres [M]

| Compte | Vidéos | Vues totales | Médiane | Record | J'aime / vues |
|---|---|---|---|---|---|
| zaylento.yt (depuis le 31/10/2026) | 81 | 252,7 M | 1,7 M | 19,5 M | 13,3 % |
| dreadarchives1 (depuis le 23/10/2026) | 52 | 53,3 M | 260 k | 14,9 M | 6,8 % |
| mikorobloxx (depuis le 02/09/2026) | 119 | 34,2 M | 87 k | 1,7 M | 11,5 % |

**Quasi-expérience chez dreadarchives1.** Il a refait les mêmes créatures avec une nouvelle formule : récit à la première personne, voix off, durée doublée, animation continue.

| Créature | Ancienne version | Nouvelle version | Facteur |
|---|---|---|---|
| Pocong | 26,9 k (65 s) | 4,4 M (175 s) | × 164 |
| Teke Teke | 21,9 k (83 s) | 2,1 M (175 s) | × 96 |
| Umibōzu | 20,3 k (71 s) | 715 k (165 s) | × 35 |
| Rokurokubi | 28,6 k (75 s) | 475 k (142 s) | × 17 |
| Skinwalker | 42,5 k (84 s) | 564 k (159 s) | × 13 |
| Gashadokuro | 73,2 k (91 s) | 688 k (157 s) | × 9 |
| Manananggal | 49,7 k (90 s) | 381 k (165 s) | × 8 |
| Oni | 189 k (85 s) | 685 k (176 s) | × 4 |
| Wendigo | 169 k (93 s) | 396 k (157 s) | × 2 |
| Dullahan | 252 k (81 s) | 268 k (157 s) | × 1 |

Dans l'ancienne version que j'ai mesurée (Mothman), 41 % des images étaient figées. Dans les nouvelles : 1 à 5 %.

**Chez mikorobloxx**, les vidéos de moins de 61 s ont une médiane d'environ 27 à 31 k vues. Au-delà de 90 s, elle passe à 224 à 401 k.

*Limite : le compte grandissait en même temps. La formule n'explique pas seule ces écarts, mais leur ampleur et leur répétition la rendent très crédible.*

**Règle qui en découle : histoire complète, 65 s minimum, cible 110 à 170 s.** Le programme de rémunération TikTok exige aussi des vidéos originales d'au moins une minute (plus 10 000 abonnés et 100 000 vues sur 30 jours).

### 3.2 Les neuf mécanismes à reproduire

1. **La règle du monde en une phrase.** « Dans cette ville, à chaque mensonge on rétrécit d'un centimètre. » Le spectateur comprend le jeu en 3 secondes et veut le voir joué. La formule fixe sert aussi de signature.
2. **L'exception.** « …sauf moi. » La règle crée la curiosité, l'exception crée le héros.
3. **La preuve par l'exemple.** Trois cas rapides et visuels montrent la règle en action. C'est la phase la plus dense en images neuves.
4. **La faille logique.** Le dénouement exploite une lacune de la règle posée au début (le concours de regards gagné avec un miroir). Le spectateur se sent intelligent et réévalue toute l'histoire.
5. **L'indice semé.** Un détail anodin des 40 premières secondes devient la clé de la fin. Chez dreadarchives, le marchand qui recompte ses crabes à la 29ᵉ seconde est le monstre de la dernière phrase.
6. **Le débat en commentaires.** Une règle précise invite à chercher la triche. Sur « Le jeu » de miko, un commentaire contestant l'honnêteté du monstre a 22,7 k J'aime. Sur le succès de zaylento, « laisse-moi deviner, c'est un zombie » en a 162 k. **Laisse volontairement une question débattable**, jamais une vraie incohérence.
7. **Le mouvement permanent.** Aucune image figée dans la 3D (0 à 0,7 % mesurés). Même un plan « fixe » respire.
8. **Le contraste mignon / horrible.** Des jouets aux couleurs vives vivent des événements terribles. Cela rend l'horreur regardable par tous et augmente le choc.
9. **La fin qui rouvre.** La dernière phrase crée une nouvelle peur au lieu de fermer l'histoire : « Ma chambre est au deuxième étage. »

### 3.3 L'avertissement stratégique

Le format « In this town » s'use. **[M]** La médiane de zaylento par tranche d'environ dix jours est passée de 5,1 M (mi-novembre) à 1,36 M, puis 551 k et 321 k ; les plus récentes ont encore peu de recul. **[M]** Le commentaire le plus aimé sous le record de dreadarchives (224 k J'aime) dit que c'est mieux que « in this town ». D'autres, très aimés, reprochent à zaylento d'avoir injecté un mème dans ses histoires.

**Donc : copie le mécanisme, pas l'emballage.** Il faut une identité propre (palette, héros récurrent, signature sonore, type de règle) et aucun mème à la mode dans le scénario.

---

## 4. LE MOTEUR D'HISTOIRE

### 4.1 Structure A : « La ville à règle » (3D)

| Temps | Fonction | Exigence |
|---|---|---|
| 0–3 s | **Règle** | Prononcée dès la première image. Le plan montre déjà la règle ou le monstre. |
| 3–8 s | **Exception ou menace** | Ce que risque le héros. |
| 8–25 s | **3 preuves** | 3 cas, 3 décors, 1 à 3 plans chacun. Un des trois est drôle ou absurde. |
| 25–40 s | **Le héros et son manque** | Nom, faiblesse, attachement. **L'indice est semé ici.** |
| 40–65 s | **Bascule** | La règle se retourne contre lui. |
| 65–100 s | **Escalade** | 3 paliers, chacun ferme une issue. |
| 100–118 s | **Faille ou révélation** | La règle, relue autrement, donne la solution ou l'horreur. |
| 118–125 s | **Dernière image** | Une phrase courte. Coupe nette au noir ou image qui relance l'ouverture. |

### 4.2 Structure B : « L'archive » (2D horreur)

| Temps | Fonction | Exigence |
|---|---|---|
| 0–2,5 s | **La créature, sans voix** | Gros plan en mouvement, avec **son bruit signature seul**. |
| 2,5–11 s | **La règle de survie** | Contre-intuitive si possible : « S'il semble loin, il est derrière toi. » |
| 11–16 s | **Fiche d'archive** | Carte-titre : nom, lieu, jauge de menace animée. Puis carte géographique avec épingle. |
| 16–31 s | **Le narrateur sur place** | Première personne, chez un ami, avec un ancien. **Les objets protecteurs sont montrés maintenant.** |
| 31–72 s | **La légende** | **Changement total de style graphique** : art populaire de la culture concernée. |
| 72–97 s | **La nuit** | La règle se vérifie. Un silence presque total avant l'apparition. |
| 97–127 s | **Le face-à-face** | Vue par une fissure, une vitre, un reflet. Le narrateur doit agir. |
| 127–145 s | **La parade** | Les objets semés servent, dans l'ordre. |
| 145–170 s | **Le prix** | Le lendemain semble calme. Puis la dernière phrase rouvre la menace. |

### 4.3 Règles d'écriture

- Phrases de **6 à 10 mots en moyenne** [M : 5,9 à 12,1 selon les vidéos ponctuées]. Une idée par phrase, une image par phrase.
- Verbes concrets et objets filmables. Interdits : « soudain une étrange sensation m'envahit », « rien ne serait plus jamais pareil ».
- **Des chiffres exacts** : 206 os, 13 pièces, 4 secondes, bunker 66. Le nombre rend le faux crédible et donne une matière à compter à l'écran.
- « Mais », « alors », « jusqu'à ce que » entre les scènes. Jamais « et puis ».
- Première personne, sauf raison forte.
- Nouvelle information ou nouveau décor **toutes les 2 à 3 secondes** en 3D.
- Longueur du texte : `durée × débit / 60`. Repères : 125 s à 235 mots/min ≈ 490 mots (français rapide, façon miko) ; 170 s à 145 mots/min ≈ 410 mots (conte horrifique).
- Pas de « abonne-toi » dans l'histoire. Pas de publicité au milieu.

### 4.4 Contrôle du scénario avant toute image

Écris le scénario, puis réponds par écrit. Si une réponse est non, réécris.

1. Un enfant de 11 ans peut-il répéter la règle après une seule écoute ?
2. La règle est-elle **montrable** sans explication ?
3. L'indice est-il présent avant la 45ᵉ seconde, et invisible à la première écoute ?
4. La fin découle-t-elle de la règle, et non du hasard ?
5. La fin se devine-t-elle dès le titre ? Si oui, déplace le retournement un cran plus loin.
6. Peut-on supprimer une phrase sans rien perdre ? Alors supprime-la.
7. Quelle question précise les gens vont-ils débattre en commentaire ?
8. Vérifie les contradictions : liste chaque règle et chaque scène qui pourrait la violer.

---

## 5. LA VOIX : ELLE FIXE LE TEMPS

**Ordre obligatoire : texte → voix → horodatage des mots → découpage → images.** On n'anime jamais avant d'avoir la voix finale, car chaque coupe s'aligne sur un mot.

- Génération : ElevenLabs, `POST /v1/text-to-speech/{voice_id}/with-timestamps`. La réponse contient `audio_base64` et l'alignement **caractère par caractère** ; regroupe-le en mots dans `words.json` (`mot`, `debut`, `fin`).
- Au 22/12/2026, la documentation présente `eleven_v4` comme le modèle le plus expressif et `eleven_multilingual_v2` comme valeur par défaut. Vérifie que le modèle choisi accepte `with-timestamps`. Sinon, aligne avec `faster-whisper`.
- Voix grave et posée pour l'horreur : **[M]** hauteur médiane autour de 104 à 109 Hz chez dreadarchives et miko, 151 Hz chez zaylento, plus jeune.
- **Supprime les silences au-delà de 0,18 s**, sauf les silences dramatiques inscrits au découpage.
- Débit : si la voix est trop lente, étire-la avec `rubberband` ou `atempo` (1,05 à 1,25 maximum), puis recalcule les horodatages.
- Dialogues : une voix distincte par personnage, 5 répliques au plus par vidéo.
- N'imite jamais la voix d'une personne réelle ni celle des comptes de référence.

---

## 6. LE DÉCOUPAGE

Produis `shots.json` avant tout rendu. Un objet par plan :

```json
{
  "id": "S014",
  "mots": [87, 93],
  "debut": 31.42, "fin": 33.18,
  "texte": "Le Compteur est déjà dans le couloir.",
  "decor": "maison_couloir_nuit",
  "sujet": "compteur",
  "valeur": "plan_large_contre_plongee",
  "camera": {"type": "travelling_avant", "amplitude": 0.8, "focale_mm": 24, "tremblement": 0.15},
  "action": "Le monstre, plié sous le plafond, tourne la tête vers l'objectif au mot « déjà ».",
  "expression": {"noe": "effroi"},
  "lumiere": "nuit_lampe_chaude",
  "sfx": [{"nom": "craquement_bois", "a": 31.6, "db": -14}],
  "transition_sortie": "coupe"
}
```

**Règles de rythme**

- 3D : 45 à 80 plans pour 125 s. Médiane visée **1,5 à 2,2 s**. Aucun plan au-delà de 5 s sans raison écrite.
- 2D : 10 à 20 coupes, mais **un événement visuel toutes les 2 à 3 s** à l'intérieur du plan (entrée, geste, lumière, recadrage).
- **La coupe tombe sur un mot, pas entre deux phrases.** Dans les séquences relevées chez zaylento, le mot fort commence souvent 50 à 120 ms *avant* la coupe. Reproduis ce décalage : l'oreille annonce, l'œil confirme.
- Jamais deux plans consécutifs de même valeur sur le même sujet. Change la taille d'au moins 30 % ou l'angle d'au moins 30°.
- Alterne : large (où ?), moyen (qui ?), gros plan (que ressent-il ?), insert (quel objet ?).
- Énumération de cas : 0,7 à 1,2 s par plan. Révélation : 3 à 5 s, caméra lente.

---

## 7. LE MOTEUR 3D (Blender)

### 7.1 Socle technique

- Blender 5.x via `bpy`, sans interface. Point de départ testé : `reference/blender_personnage.py`, résultat dans `reference/apercu_personnage.png`. **C'est le plancher, pas l'objectif.** Dépendances : `pip install bpy numpy pillow opencv-python-headless` (`bpy` 5.3.1 testé avec Python 3.13) ; sur un serveur Linux sans écran, EEVEE demande aussi `libegl1` et `EGL_PLATFORM=surfaceless`. Polices libres : Outfit, Open Sans, Fira Sans (Google Fonts, licence OFL).
- Moteur **EEVEE** pour la production, Cycles pour les plans fixes difficiles.
- **GPU obligatoire en production.** Mesure réelle sans GPU (4 cœurs chargés) : 21 à 33 s par image en 540 × 960, soit plus d'une journée pour 125 s à 30 i/s. Mesure d'abord ta machine sur 10 images, puis annonce le temps total avant de lancer.
- Réglages : AgX, look « Medium High Contrast », 16 à 32 échantillons, flou de mouvement à 180°, ombres douces, occlusion ambiante, rebond de lumière activé.
- Architecture : une bibliothèque d'éléments paramétriques (`perso()`, `immeuble()`, `rue()`, `lampadaire()`, `monstre()`), jamais un script jetable par vidéo.

### 7.2 Le personnage cube

**Proportions testées** (unités Blender) :

| Pièce | Taille L × P × H | Arrondi | Position |
|---|---|---|---|
| Torse | 2 × 1 × 2 | 0,08 | centre à z = 3 |
| Bras | 0,98 × 0,98 × 2 | 0,08 | pivot à l'épaule, x = ± 1,52, z = 3,8 |
| Jambe | 0,98 × 0,98 × 2 | 0,08 | pivot à la hanche, x = ± 0,5, z = 2 |
| Tête | 1,3 × 1,2 × 1,22 | **0,20** | centre à z = 4,68 |

- **Un pivot (Empty) par articulation**, placé à l'épaule, à la hanche et au cou. Sans lui, l'animation sera fausse.
- **L'arrondi fait la moitié du rendu** : 4 segments, lissage activé. Sans biseau, les arêtes n'attrapent pas la lumière et l'image fait « prototype ».
- **Visage = dessin plat**, jamais modelé. Texture PNG transparente 1024 px sur un plan à 1 cm devant la tête. Traits brun très foncé, pas noir pur.
- **12 expressions minimum** : neutre, sourire, sourire en coin, inquiet, effroi (yeux ronds, petite bouche ovale), cri, colère, triste, larmes, fatigué, dégoût, sourire inhumain. Exagère : l'expression doit se lire en 0,3 s sur un téléphone.
- Changement d'expression : échange instantané de texture, calé sur un mot, avec écrasement/étirement de la tête (1,06 puis 0,97 puis 1,0 en 6 images). Clignement toutes les 2 à 4 s.
- **Cheveux** : 20 à 40 mèches en volumes arrondis, tailles et rotations variées. La silhouette des cheveux doit identifier le personnage à contre-jour.
- **Vêtements en relief** : col, bretelles, poches, fermeture, coutures, semelles, foulard. Il faut au moins 6 détails visibles en plan moyen.
- **Fiche de personnage** : 3 couleurs dominantes, 1 accessoire signature, 1 silhouette. Rends une planche face/profil/dos/12 expressions et fais-la valider avant de continuer.

### 7.3 Animation

- Pas de marche robotique. Cycle : jambes ± 35°, bras opposés ± 30°, rebond vertical 0,08, inclinaison du torse 4°, tête en retard de 2 images.
- Course : jambes ± 60°, torse penché 15°, bras très amples.
- **Anticipation → action → dépassement → retour** sur chaque geste important.
- Tout personnage à l'écran respire (échelle verticale du torse ± 1,2 %, période 3 s) et bouge un peu la tête, avec une phase aléatoire.
- Foules : 15 à 60 figurants par instances, 6 tenues, 8 coiffures, phases décalées. Aucun clone synchronisé.
- Contacts : pieds au sol, aucune traversée de mur ou d'objet. Vérifie par distance minimale entre volumes englobants.

### 7.4 Les mondes

Un décor réussi se juge à sa **densité**. Chaque plan large contient au moins trois couches de profondeur (avant-plan flou ou sombre, sujet, arrière-plan bâti) et **aucun horizon vide**.

- **Rue** : façades de 4 couleurs, corniches, encadrements de fenêtre en relief, auvents rayés, lampadaires, bouches d'incendie, bacs à fleurs, câbles, marquage au sol, trottoirs, voitures simples, silhouettes d'immeubles au loin.
- **Matières** : aucune couleur unie. Variation de teinte ± 6 à 15 % par bruit procédural, légère usure des arêtes, joints entre dalles.
- **Fenêtres** : grille d'émission aléatoire, environ 25 % allumées la nuit, deux températures de blanc.
- **Air** : poussière, cendres, feuilles, pluie, neige ou lucioles selon la scène. **Toujours des particules** : elles donnent l'échelle et la vie.
- **Textes dans le décor** : panneaux et écrans courts, lisibles, sans faute, dans la langue de la vidéo.
- 4 à 7 décors par vidéo, réutilisés sous plusieurs lumières.

### 7.5 Lumière et couleur

**Une couleur dominante par scène, jamais un éclairage neutre.** Écris un « script couleur » : une vignette de couleur par scène, dans l'ordre, et vérifie qu'elle raconte la courbe émotionnelle.

| Situation | Recette |
|---|---|
| Quotidien trompeur | Ciel bleu saturé, soleil chaud à 45°, ombres bleutées nettes |
| Fin du monde | Dégradé orange `#F2873A` → prune, brume rouge, contre-jour orange |
| Nuit urbaine | Ciel bleu nuit `#1A2350`, fenêtres jaunes, sources blanches très fortes avec halo |
| Nuit de conte | Bleu saturé presque monochrome, une seule source chaude (bougie, fenêtre) |
| Souvenir | Sépia ou rouge monochrome, vignettage marqué, contraste réduit |
| Danger | Noir + un rouge ou un vert unique, visage éclairé par dessous |
| Révélation | Une seule source, sujet détouré, le reste disparaît |

- Trois lumières au minimum : principale, contre-jour coloré, remplissage teinté. **Le contre-jour est obligatoire** : il détache le cube du fond.
- Faisceaux : cônes transparents émissifs avec dégradé, moins coûteux qu'un vrai volume et très lisibles. Limite leur nombre : au-delà de 6 superposés, l'image blanchit.
- Halo sur les seules sources lumineuses. **Un visage ne doit jamais être brûlé** (défaut visible dans certains plans de zaylento : ne le reproduis pas).

### 7.6 Le monstre

- **Silhouette reconnaissable en noir sur blanc**, taille 3 à 6 fois celle du héros.
- Une seule anomalie forte : bouche trop large, bras jusqu'au sol, tête fissurée, dents en collier de perles. Pas cinq.
- Yeux : disques blancs ou émissifs **sans paupières**, fixes.
- Trois temps : 1) indice (ombre, bruit, lumière qui faiblit), 2) fragment (main, œil), 3) corps entier en contre-plongée. Ne montre le corps entier dès l'ouverture que si la règle l'exige.
- Mouvement **inhumain** : trop lent puis instantané. Déplacement entre deux coupes, tête qui tourne sans le corps, immobilité totale pendant que tout bouge.
- Pas de sang ni de gore. L'horreur passe par la conséquence : un lit vide, des lunettes sur l'oreiller, une valise.

### 7.7 Caméra

- Vertical 9:16, focale équivalente 20 à 28 mm pour le spectaculaire, 40 à 60 mm pour l'émotion.
- **Toujours en mouvement.** Catalogue : drone qui plonge vers la rue, travelling avant lent sur visage, travelling arrière qui révèle, orbite de 15°, contre-plongée sur le monstre, plongée sur le héros seul, vue subjective, suivi de dos, passage à travers une fenêtre, ras du sol.
- Lissage en entrée et sortie, mais démarre **déjà lancé** : coupe au milieu du mouvement, pas au repos.
- Micro-tremblement par bruit de basse fréquence, 0,1 à 0,3°. Secousse forte (6 à 10 images, amortie) sur les impacts.
- Le visage reste dans les 20 à 60 % de la hauteur. Rien d'essentiel sous 80 % ni dans les 12 % de droite, recouverts par l'interface TikTok.

### 7.8 Les deux presets

| | `ville_cube` | `conte_sombre` |
|---|---|---|
| Matière | Plastique doux, bruit léger | Textures marquées : pavés, bois, tuiles, tissu |
| Palette | Vive, propre, ciels en dégradé | Saturée et sombre, rouges profonds, bleus nocturnes |
| Ombres | Douces | Dures, noires, contrastées |
| Décors | Ville, bunker, gratte-ciel, laboratoire | Village à colombages, puits, église, forêt d'automne |
| Cheveux | Volumes simples | Mèches fines, coiffures anime **originales** |
| Ouverture | Drone sur la ville | Rotation floue de 0,2 s |
| Débit | 150 à 180 mots/min | 230 à 255 mots/min |
| Plan médian | 1,5 à 2,0 s | 1,2 à 2,0 s |

---

## 8. LE MOTEUR 2D (préset `archives`)

### 8.1 Socle technique

- Rendu **SVG ou Canvas dans Chromium piloté par Playwright**, image par image : la page expose `renderAt(t)`, purement déterministe. Aucune minuterie, aucune animation CSS, hasard à graine fixe. Capture 1080 × 1920, puis FFmpeg.
- 60 i/s : le calcul est léger, il n'y a pas d'excuse.

### 8.2 Ce qui rend cette 2D belle

1. **Créature articulée en 15 à 30 pièces** (crâne, mâchoire, cou, côtes, bras en 3 segments, doigts, cuisses, tibias, vêtements, accessoires), chacune avec 2 à 3 tons d'ombre à bords nets.
2. **Liseré de contre-jour** : copie du contour décalée de 2 à 4 px du côté de la lumière, couleur du ciel couchant. C'est le détail qui fait passer du « clipart » à l'illustration.
3. **6 à 10 plans de parallaxe** : ciel dégradé, nuages, montagnes, végétation lointaine, sol, reflets, avant-plan flou.
4. **Eau et reflets** : copie retournée, 25 % d'opacité, déformée par une sinusoïde.
5. **Vie permanente** : herbe qui ondule, oiseaux, pluie, lucioles, fumée, lampe qui vacille.
6. **Lumière dessinée** : rayons à travers les planches, halo de lampe, vignettage, grain à 3–5 %.
7. **Contraste de style** : le narrateur est simple (tête ronde blanche, deux points, un accessoire vif), la créature est détaillée. Il est nous, elle est réelle.

### 8.3 La légende change de médium

Pendant le récit ancien, **quitte complètement le style principal** pour un art populaire lié à la culture. C'est l'idée visuelle la plus distinctive de ce compte. Exemples observés : ombres sur peau tendue (Venezuela), estampe avec cartouche et sceau rouge (Japon), panneaux brodés à bordure en dents de scie (Louisiane). Pour une série française : vitrail, bois gravé, image d'Épinal, enluminure, tapisserie.

### 8.4 Les écrans signature

- **Fiche d'archive** : nom en capitales, sous-titre entre crochets, **jauge de menace** segmentée qui se remplit du vert au rouge, portrait encadré animé, lieu et particularité, objets protecteurs en ornement.
- **Carte** : contour du pays, ligne lumineuse, épingle qui tombe, nom du lieu.
- **Compteur visuel** : bâtons, pièces, jours, notes. Chaque nombre prononcé s'inscrit à l'écran au moment exact.
- **Vue subjective cadrée** : fissure, trou de serrure, vitre embuée, rétroviseur.

### 8.5 Animation des créatures

Marche avec cinématique inverse, pieds verrouillés au sol, balancement du sac ou des cheveux en retard de 4 à 8 images. La tête reste stable pendant que le corps bouge : c'est ce qui dérange. Un seul regard caméra par vidéo, au meilleur moment.

---

## 9. TRANSITIONS ET MONTAGE

**Le point que tout le monde rate : il n'y a presque pas de transitions.** Dans toutes les séquences de coupe 3D examinées image par image (plus de dix, chez zaylento et miko), ce sont des **coupes franches**. L'énergie vient de la caméra déjà en mouvement et de l'alignement sur la voix.

| Transition | Où | Réglage |
|---|---|---|
| **Coupe franche** | 95 % des cas en 3D | Sur un mot, caméra lancée des deux côtés |
| **Ouverture en rotation floue** | Première image du preset `conte_sombre` | 0,20 s, −75° → 0°, zoom 1,55 → 1,0, ralentissement cubique, flou réel. **[O]** Présente sur les 5 vidéos longues de miko examinées. Code testé : `spin_open()` |
| **Fondu par le noir** | 2D, changement de temps ou de lieu | 0,15 à 0,25 s de chaque côté, les sous-titres s'éteignent avec l'image |
| **Extinction** | Panne, disparition | 2 à 4 images noires, puis l'image revient *modifiée* |
| **Raccord de forme** | 1 ou 2 fois par vidéo | Œil → lune, bouche → puits, porte → cercueil |
| **Flash blanc** | Foudre ou explosion uniquement | 1 à 2 images |

Interdits : balayages, glitchs décoratifs, zooms élastiques, cubes, pages tournées, autocollants, emojis.

---

## 10. SOUS-TITRES

Les zones et couleurs ci-dessous ont été relevées sur les images ; les polices sont des équivalents libres très proches, pas une identification certaine.

| | `ville_cube` | `conte_sombre` | `archives` |
|---|---|---|---|
| Quantité | 1 mot | 1 mot | 1 à 3 mots |
| Police | Outfit 800 | Open Sans 800 | Fira Sans 700 |
| Couleur | `#E3FF0B` | `#FFFFFF` | Dit : blanc ; en cours : accent (`#F64272` sur El Silbón) ; à venir : gris |
| Contour | Noir, ≈ 13 % du corps + ombre douce | Noir, ≈ 10 % | Noir fin + ombre |
| Centre vertical | 69,5 % de la hauteur | 66,5 % | 80 % |
| Animation | Ressort (ci-dessous) | Aucune | Apparition en 2 images |

**Courbe exacte du rebond**, relevée à 60 i/s sur zaylento (échelle, 1,0 = taille finale) :

```
image :   0    1    2    3    4    5    6    7    8    9   10   11   12   13   14   15
échelle: .09  .46  .86 1.16 1.30 1.30 1.19 1.05  .93  .86  .84  .87  .91  .96  .99 1.00
```

Elle est codée dans `pop_scale()` de `reference/effets.py`, aperçu dans `reference/apercu_effets.jpg`. À 30 i/s, prends une valeur sur deux.

- Le mot apparaît à son début exact, tolérance ± 40 ms, et reste jusqu'au suivant.
- Le texte vient du **scénario**, jamais de la transcription automatique.
- Mot long : réduis pour tenir dans 86 % de la largeur. Aucune coupure de mot.
- Le sous-titre ne couvre jamais un visage ni un indice visuel : déplace la caméra, pas le texte.
- Préset `archives` : change la couleur d'accent à chaque vidéo selon la créature.

---

## 11. BRUITAGES

### 11.1 Ce que j'ai mesuré

- **zaylento** : 55 % des coupes coïncident avec une poussée de graves (30–100 Hz) de plus de 9 dB, contre 30 % à des instants pris au hasard. Il y a donc un **impact sourd et discret sur environ une coupe sur deux**, sous une musique continue. Bruitages d'écran, de compte à rebours et de créature aux moments clés.
- **miko** : aucun lien mesurable entre bruitages et coupes. Voix très en avant et nappe sombre discrète. **La preuve qu'un son sobre peut faire 1,7 M de vues.**
- **dreadarchives** : les bruitages **font partie de l'intrigue**. Sifflement d'ouverture, grenouilles qui se taisent, fouet, aboiement, oiseaux du matin. Le fond passe de −20 dB à **−41 dB** vers 80–85 s : un quasi-silence juste avant que la menace revienne.

*Limite : une seule vidéo par compte a été séparée en pistes. Et on ne peut pas retrouver les fichiers sources exacts des bruitages à partir d'un mixage compressé. La bibliothèque ci-dessous recrée les mêmes fonctions sonores, avec des droits clairs.*

### 11.2 Principe

Trois couches, dans cet ordre : **1) ambiance** du lieu en continu, **2) bruitages réalistes** de ce qu'on voit, **3) accents dramatiques**, rares. Si tout est souligné, rien ne l'est : **8 à 14 accents forts par vidéo au maximum**.

### 11.3 Bibliothèque à générer

ElevenLabs, `POST /v1/sound-generation`, paramètres `text`, `duration_seconds` (0,5 à 30), `prompt_influence` (0 à 1), `loop`. Utilise **`eleven_text_to_sound_v3`** : la v2 est annoncée comme retirée le 1ᵉʳ mars 2027. Génère 3 variantes, écoute-les, garde la meilleure, puis normalise.

| Nom | Usage | Prompt | Durée |
|---|---|---|---|
| `impact_coupe` | Une coupe sur deux (3D) | `Very short deep sub bass thump, soft attack, no reverb, cinematic edit accent` | 0,5 s |
| `impact_revelation` | 1 à 2 fois | `Massive cinematic low boom with metallic tail, dark, horror trailer hit` | 3 s |
| `spin_open` | Ouverture `conte_sombre` | `Fast spinning whoosh, air rushing, ends abruptly` | 0,5 s |
| `whoosh_camera` | Mouvement rapide | `Soft quick air whoosh, subtle, clean` | 0,6 s |
| `montee` | 2 à 4 s avant révélation | `Slow rising tension drone with reversed cymbal, stops suddenly` | 4 s |
| `coeur` | Attente, traque | `Slow deep human heartbeat, close, muffled, isolated` | 6 s, boucle |
| `souffle_monstre` | Présence hors champ | `Large creature slow wet breathing, close, dark room` | 5 s |
| `pas_monstre` | Approche | `Single very heavy giant footstep, ground rumble, distant` | 1,5 s |
| `os` | Articulations, tête qui tourne | `Dry bones clicking and cracking slowly, close microphone` | 2 s |
| `cri_monstre` | Une seule fois | `Inhuman distorted creature shriek, layered, short` | 2 s |
| `grincement_porte` | Intrusion | `Old wooden door creaking open very slowly` | 3 s |
| `craquement_bois` | Suspense en intérieur | `Single wooden floorboard creak at night, quiet house` | 1 s |
| `coups_porte` | Menace | `Three slow knocks on a thick wooden door, interior perspective` | 3 s |
| `panne` | Extinction | `Electrical power shutdown, hum winding down, final clunk` | 2 s |
| `neon` | Lumière qui vacille | `Fluorescent light flickering buzz, irregular` | 3 s |
| `alarme` | Alerte | `Distant civil defense siren, foggy town, eerie` | 6 s |
| `ecran_erreur` | Message, scanner | `Retro computer error beep, two tones, short` | 0,7 s |
| `cliquetis_compteur` | Nombre qui change | `Mechanical split-flap display flipping, short` | 1 s |
| `orage` | Bascule | `Close thunder crack followed by rolling rumble` | 5 s |
| `pluie` | Ambiance | `Steady night rain on roof, interior perspective` | 20 s, boucle |
| `nuit_campagne` | Ambiance | `Quiet countryside night, crickets and distant frogs` | 20 s, boucle |
| `ville_jour` | Ambiance | `Cheerful small town street ambience, birds, distant voices` | 20 s, boucle |
| `vent` | Vide, solitude | `Cold low wind through empty street, hollow` | 20 s, boucle |
| `foule_peur` | Panique | `Small crowd gasping then murmuring in fear` | 3 s |
| `foule_joie` | Fausse victoire | `Small crowd cheering and clapping outdoors` | 4 s |
| `acouphene` | Choc | `High pitched ear ringing fading in, everything muffled` | 4 s |

**Chaque créature reçoit un son signature unique**, reconnaissable en une seconde, entendu dès l'ouverture et à la fin. C'est un actif de marque.

### 11.4 Le silence

Une fois par vidéo, coupe **tout** (musique et ambiance) pendant 0,6 à 1,5 s juste avant la révélation. Le contraste fait plus peur que n'importe quel bruit.

---

## 12. MUSIQUE ET MIXAGE

- Musique originale générée ou sous licence. ElevenLabs Music : `music_v2_5` (`music_v1` disparaît le 31/01/2027). Demande une version instrumentale.
- **Ne prends pas de titre connu** : TikTok prévient que les vidéos utilisant une musique protégée plus d'une minute risquent d'être rendues muettes.
- Trois états : `mystere` (nappe, notes isolées), `poursuite` (pulsation grave), `revelation` (accord tenu, ou rien). Change d'état sur les bascules du scénario.
- Prompt type : `Dark minimal suspense underscore, low strings drone, sparse music box notes, slow pulse, minor key, no drums, no melody hook, leaves space for narration, instrumental`.

| Élément | Niveau |
|---|---|
| Voix | Référence, compression 3:1, coupe-bas 80 Hz |
| Musique sous voix | 10 à 16 dB sous la voix, creusée autour de 2–4 kHz, atténuation automatique |
| Ambiance | 20 à 26 dB sous la voix |
| Bruitages réalistes | 8 à 14 dB sous la voix |
| Accents | Jusqu'au niveau de la voix, **jamais sur un mot important** |
| **Master** | **−14 LUFS intégrés (± 1), pic réel ≤ −1 dBTP** |

*Les 17 vidéos mesurées vont de −13,1 à −21,7 LUFS : une cible propre te place parmi les plus présentes sans saturer.*

---

## 13. ARCHITECTURE ET FLUX

```
studio/
  histoires/<slug>/   story.yaml  script.md  words.json  shots.json  couleurs.png
  moteur3d/           persos/  decors/  monstres/  lumieres/  cameras/  rendu.py
  moteur2d/           scenes/  rigs/  styles_legende/  rendu.mjs
  audio/              voix.py  sfx.py  musique.py  mix.py  bibliotheque/
  montage/            soustitres.py  effets.py  assemblage.py
  controle/           qa.py  planche.py
  sorties/<slug>/     brouillon.mp4  final.mp4  couverture.jpg  rapport_qa.md
```

| Commande | Résultat | Arrêt obligatoire |
|---|---|---|
| `studio script <slug>` | Scénario + réponses de la section 4.4 | **Validation humaine** |
| `studio voix <slug>` | Voix + `words.json` | |
| `studio decoupage <slug>` | `shots.json` + script couleur | |
| `studio persos <slug>` | Planches personnages et monstre | **Validation humaine** |
| `studio animatique <slug>` | Vidéo basse définition complète, avec voix et sous-titres | **Validation humaine** |
| `studio rendu <slug> [--plans S01-S12]` | Images finales, reprise possible | |
| `studio mix <slug>` | Bande-son masterisée | |
| `studio final <slug>` | `final.mp4` + rapport qualité | |

**Exigences**

- Chaque étape est mise en cache et relançable plan par plan. Corriger un plan ne relance jamais toute la vidéo.
- L'animatique passe **avant** tout rendu final : 90 % des problèmes de rythme se voient en 360p.
- Clés d'API en variables d'environnement, jamais dans le code ni dans les journaux.
- Export : H.264 High, `yuv420p`, 1080 × 1920, 60 i/s (30 toléré), CRF 16 à 18, AAC 320 kb/s, `+faststart`.

---

## 14. CONTRÔLE QUALITÉ

### 14.1 Tests automatiques (`qa.py`, bloquants)

| Test | Seuil |
|---|---|
| Durée | ≥ 65 s et à ± 5 % de la cible |
| Images figées (différence moyenne < 0,15/255) | ≤ 1 % en 3D, ≤ 4 % en 2D, hors noirs voulus |
| Durée médiane des plans | 3D : 1,2 à 2,3 s |
| Plan le plus long | 3D : ≤ 5 s ; 2D : événement visuel au moins toutes les 3 s |
| Premier mot (3D) | ≤ 0,15 s |
| Synchro sous-titres | ± 40 ms |
| Images noires involontaires | 0 |
| Visages brûlés (> 98 % de luminance) | < 2 % de la surface du visage |
| Loudness / pic | −14 LUFS ± 1 / ≤ −1 dBTP |
| Écart voix / fond | ≥ 8 dB |
| Silences involontaires > 0,35 s | 0 |
| Zone d'interface TikTok | Rien d'essentiel dans les 20 % du bas ni les 12 % de droite |

### 14.2 Contrôle visuel (tu ouvres les images)

Génère une planche d'une image par plan et **note chaque plan de 1 à 5**. Tout plan sous 4 est refait.

- [ ] Compréhensible sans le son, en une demi-seconde ?
- [ ] Le sujet se détache du fond (contre-jour, contraste, flou) ?
- [ ] Trois couches de profondeur, aucun vide ?
- [ ] Une couleur dominante claire ?
- [ ] Expression lisible sur un écran de téléphone ?
- [ ] Aucun objet qui flotte, traverse ou clignote ?
- [ ] Personnage identique à sa fiche ?
- [ ] L'image montre-t-elle exactement la phrase prononcée ?

### 14.3 Test des trois premières secondes

Exporte les images à 0, 0,5, 1, 2 et 3 s. À 0 s, il doit déjà y avoir **un sujet, un mouvement et une anomalie**. Propose **trois ouvertures différentes** et justifie ton choix.

---

## 15. ORIGINALITÉ, DROITS, CONFIANCE

- **Interdit** : reprendre les personnages, textes, plans, bruitages ou voix des trois comptes ; utiliser des personnages d'anime reconnaissables (les spectateurs de miko citent Killua et Ichigo) ; importer des objets du catalogue Roblox ; employer le nom ou le logo Roblox comme marque.
- **Autorisé** : le genre, la structure, le rythme, les personnages en cubes de conception originale, les légendes du domaine public.
- **Folklore** : vérifie chaque légende dans deux sources sérieuses. Indique ce qui est inventé. N'attribue pas une invention à une culture réelle.
- **Étiquette IA** : active la mention de contenu généré par IA de TikTok dès que la règle l'exige (au minimum pour toute scène réaliste). Voix synthétique : dans le doute, active-la.
- **Public jeune** : pas de gore, de sexualisation, d'automutilation, ni de défi dangereux reproductible.
- Note l'origine et la licence de chaque élément dans `credits.md`.

---

## 16. ERREURS QUI TUENT CE FORMAT

1. Un générateur vidéo IA : personnages qui changent à chaque plan.
2. Une caméra fixe, un ciel vide, un sol uni.
3. Des cubes sans arrondi, sans contre-jour, sans détail de vêtement.
4. Commencer par un logo, un « salut » ou un fondu.
5. Une règle compliquée ou deux règles à la fois.
6. Expliquer la chute après l'avoir montrée.
7. Un bruitage sur chaque coupe et une musique trop forte.
8. Des transitions voyantes pour masquer un manque de mise en scène.
9. Des sous-titres avec des fautes ou en retard.
10. Rendre deux heures d'images avant d'avoir validé l'animatique.

---

## 17. PREMIÈRE COMMANDE : ÉPISODE PILOTE 3D (scénario original)

**Titre : « Cent »** · préset `conte_sombre` · français · 353 mots, soit 95 à 105 s à 240 mots/min avec les silences.

### Scénario

> Dans cette ville, nous devons toujours être exactement cent. Pas quatre-vingt-dix-neuf. Pas cent un.
>
> Chaque nuit, à minuit, le Compteur descend la rue et nous compte. Si le compte est bon, il repart. Sinon, il corrige.
>
> Il y a trois règles. Un : à minuit, chacun est chez soi. Deux : personne ne bouge. Trois : il ne regarde jamais les visages. Il écoute les cœurs.
>
> Il y a dix ans, un voyageur s'est endormi dans la gare. Cent un. Au matin, il ne restait que sa valise.
>
> L'année suivante, le boulanger est mort. Quatre-vingt-dix-neuf. Au matin, un inconnu était assis dans sa cuisine. Il ne savait pas comment il était arrivé là.
>
> Depuis, un grand panneau affiche le compte sur la place. Cent. Toujours cent.
>
> Moi, c'est Noé. Cet hiver, je suis tombé dans le lac gelé. Papa m'a sorti au bout de vingt minutes. Tout le monde a crié au miracle. Je n'ai même pas attrapé un rhume.
>
> Cette nuit-là, le Compteur s'est arrêté très longtemps devant notre maison. Puis il est reparti. Cent.
>
> Au printemps, maman a annoncé qu'elle attendait un bébé. Personne n'a applaudi. Tout le monde avait fait le calcul.
>
> Les voisins ont cessé de nous parler. Quelqu'un a peint « 101 » sur notre porte.
>
> Fin août, ma sœur est née. Il était vingt-trois heures.
>
> Papi a mis son manteau. Il a posé ses clés sur la table. « Je suis vieux, Noé. Cent un moins un. »
>
> J'ai bloqué la porte. Trop tard. Minuit.
>
> Le Compteur était déjà dans le couloir. Plié en quatre sous le plafond.
>
> Il s'est penché sur papi. Sur papa. Sur maman. Sur le berceau. Il a tendu l'oreille.
>
> Puis il s'est tourné vers moi. Une seconde. Cinq. Dix.
>
> Et il est parti.
>
> Dehors, le panneau affichait cent. Toute la ville a hurlé de joie.
>
> Mais moi, je comptais. Cent habitants, plus ma sœur. Ça fait cent un.
>
> Le Compteur ne se trompe jamais. Il écoute les cœurs. Et celui de ma sœur battait déjà, dans le ventre de maman. Depuis cet hiver. Depuis la nuit du lac.
>
> Alors j'ai posé la main sur ma poitrine.
>
> Et j'ai attendu.

**Pourquoi ce scénario fonctionne.** La règle tient en une phrase. L'indice (« pas même un rhume ») passe pour un détail. La révélation relit toute l'histoire : la nuit où Noé meurt, un nouveau cœur remplace le sien, donc le compte reste juste. La question à débattre : « Noé est-il mort, et depuis quand le sait-il ? »

### Direction visuelle

- **Lieu** : village à colombages, place pavée, panneau à palettes mécaniques « 100 », lac, gare.
- **Noé** : bonnet bleu, cheveux noirs en épis, pull crème à grosse maille. **Subtilité à respecter : après le lac, aucune buée ne sort de sa bouche en hiver, contrairement aux autres.** Ne jamais le souligner.
- **Le Compteur** : silhouette de 6 mètres, manteau de bedeau, bras qui touchent le sol, **pas d'yeux, une oreille immense de chaque côté**, boulier d'os à la ceinture. Son signature : trois clics de boulier.
- **Script couleur** : or trompeur (place) → bleu saturé (minuit) → sépia rouge (souvenirs) → blanc glacé (lac) → vert printemps terni → nuit chaude (naissance) → bleu-noir (couloir) → or éclatant (fausse joie) → bleu presque noir (dernière image).

### Plans clés

| Moment | Plan | Son |
|---|---|---|
| « exactement cent » | Rotation floue, puis Noé de dos face à 99 habitants alignés, le Compteur derrière eux | `spin_open`, trois clics |
| « Pas cent un » | Gros plan sur le panneau : 100 → 101 → 100 | `cliquetis_compteur` |
| « il corrige » | Contre-plongée, une main immense entre par le haut du cadre | `os` |
| « Il écoute les cœurs » | Travelling avant dans l'oreille du Compteur | `coeur`, seul |
| « sa valise » | Quai vide, valise ouverte, un chapeau roule | `vent` |
| « un inconnu » | Homme en pyjama à table, pain fumant, expression perdue | Horloge |
| « le lac gelé » | Plongée verticale : trou noir dans le blanc, silhouette dessous | Tout s'étouffe, `acouphene` |
| « pas même un rhume » | Noé sourit, couverture sur le dos ; les autres soufflent de la buée, pas lui | Rire léger |
| « très longtemps » | Fenêtre de Noé, l'oreille se colle à la vitre | `souffle_monstre` |
| « Personne n'a applaudi » | Travelling sur 12 visages figés | Silence de 0,6 s |
| « Cent un moins un » | Les clés posées sur la table, gros plan | Métal sur bois |
| « dans le couloir » | Grand angle, monstre plié sous le plafond, lampe qui oscille | `craquement_bois` |
| « Une seconde. Cinq. Dix. » | Oreille contre Noé, travelling avant très lent, 4 s | **Aucun battement de cœur.** Les autres en avaient un. |
| « Et il est parti » | Couloir vide, rideau qui bouge | `vent` |
| « hurlé de joie » | Drone montant, confettis, foule | `foule_joie` |
| « Ça fait cent un » | Noé immobile au milieu de la fête, la caméra tourne autour de lui | La fête s'étouffe |
| « la nuit du lac » | Flash du lac, puis ventre de maman, même cadrage | Un battement |
| « main sur ma poitrine » | Gros plan sur la main, puis le visage | Silence total |
| « Et j'ai attendu » | Fixité, 1,5 s. Noir sec. | Trois clics de boulier |

**Le meilleur effet est sonore** : quand le Compteur écoute chaque membre de la famille, on entend un cœur. Devant Noé, on n'entend rien. Le spectateur attentif comprend avant la voix, et revient vérifier.

---

## 18. DEUXIÈME COMMANDE : ÉPISODE PILOTE 2D

**Titre : « Si tu entends l'essieu grincer »** · préset `archives` · l'Ankou, Bretagne.

Base traditionnelle à revérifier avant production (section 15) : l'Ankou, serviteur de la mort, conduit une charrette dont l'essieu grince ; selon certaines versions, le dernier mort de l'année dans une paroisse devient l'Ankou de l'année suivante.

- **Ouverture** : roue de charrette en gros plan, grincement seul pendant 2,5 s.
- **Règle** : « Si tu entends l'essieu grincer, quelqu'un va mourir. S'il s'arrête, c'est toi. »
- **Fiche** : jauge de menace, « Finistère », particularité « ne vient jamais les mains vides ».
- **Narrateur** : passe le réveillon chez son ami Yann. La grand-mère interdit à quiconque de sortir le 31 décembre avant minuit.
- **Légende** : en **vitrail d'église**, plombs noirs et lumière traversante. Le dernier mort de l'année prend les rênes.
- **Indice** : cette année, au village, *personne* n'est mort depuis des mois. Tout le monde s'en réjouit.
- **Nuit** : 23 h 50, le grincement approche. 23 h 58, il s'arrête devant la maison.
- **Face-à-face** : par le volet, la charrette. **Le siège du conducteur est vide.** Les rênes sont tendues vers la fenêtre.
- **Dernière phrase** : « Il est vingt-trois heures cinquante-neuf. Et il manque toujours un mort. »

Sujet idéal pour une publication le 31 décembre.

---

## 19. LIVRABLES, ORDRE ET ACCEPTATION

| Jalon | Livrable | Accepté si |
|---|---|---|
| **1. Preuve visuelle** | 3 images fixes 1080 × 1920 : Noé en plan moyen, place du village, Compteur dans le couloir | Confondables avec le niveau des références, à côté d'elles |
| **2. Preuve de mouvement** | 10 premières secondes finies, avec son | Sections 14.1 et 14.3 validées |
| **3. Animatique** | Vidéo « Cent » complète en basse définition | L'histoire se comprend sans explication |
| **4. Pilote 3D** | `final.mp4`, couverture, rapport qualité | Tous les tests passent, aucun plan sous 4/5 |
| **5. Moteur 2D** | Pilote Ankou, même processus | Idem |
| **6. Industrialisation** | Documentation, nouvel épisode produit à partir d'une seule phrase d'idée | Nouveau monde sans modifier le cœur du code |

**Ne passe pas au jalon suivant sans validation.** À chaque jalon, livre : ce qui est fait, ce que tu as vérifié et comment, les défauts restants, les captures.

**Commence maintenant par le jalon 1.** Avant de coder, réponds en 15 lignes maximum : ta machine et son GPU, le temps de rendu mesuré sur 10 images, tes choix de voix et de palette, et les trois risques que tu vois.
