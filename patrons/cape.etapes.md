# Cape à capuche : étapes

Ensemble « médiéval » vu par Thomas sur un site marchand (fil « Concevoir l'ensemble médiéval »,
2026-12-01). Ce patron n'en est pas une copie : il est construit sur les mesures du tableau homme.

Généré par `outils/cape/build.py`. Gamme **homme**, tailles 44 à 54 (`mesures/homme/T*.smms`).
Matière : chaîne et trame (drap de laine ou laine mélangée, gabardine, métis lin et coton épais) ;
capuche doublée.

## Choix de modèle (à valider à l'essayage)

| Variable | Valeur (44) | Pourquoi |
| --- | --- | --- |
| `#encolure` | tour de cou + 4 = 42 | La cape passe sur le col officier de la tunique. |
| `#r_enc` | encolure / π = 13,4 | Demi-cercle : l'encolure fait un demi-tour de ce rayon. |
| `#laize` | 150 | Largeur du tissu : elle borne la longueur (voir plus bas). |
| `#longueur` | le plus court de hauteur nuque − 15 et laize − `#r_enc` − 6 = 130,6 | Du cou à 15 cm du sol si la laize le permet. |
| `#rayon` | `#r_enc` + `#longueur` = 144 | Rayon du bas. |
| `#a_epaule` | 45° | Épaule à mi-chemin, cran pour la capuche. |
| `#haut_cap` | stature × 0,21 + 3 = 38,7 | Capuche profonde, qui couvre le front. |
| `#prof_cap` | tour de cou × 0,75 + 3 = 31,5 | Profondeur, du bord du visage à l'arrière de la tête. |

Cape **d'une seule pièce**, sans aucune couture (Thomas, 2026-12-02). Fermeture : une agrafe en
cuir au milieu devant, à l'encolure ; les deux bords du devant se touchent bord à bord jusqu'en bas,
sans croisure.

## Coupe et laize

Le tissu est plié **dans la largeur** (on ramène une extrémité de la pièce sur l'autre). Le pli est
le milieu dos ; le milieu devant suit la lisière, en droit fil. Le quart de cercle doit donc tenir
dans la laize : rayon + rentré 3 + ourlet 1,5 + 1,5 de lisière ≤ laize.

En 150 cm, le rayon est limité à 144 cm : la cape s'arrête à environ 24 cm du sol pour une stature
de 170 cm (le tableau homme), à mi-mollet bas. Pour une cape plus longue : tissu de 160 cm, ou
changer `#laize`… et donc la laize achetée.

Métrage (laize 150) : deux fois le rayon plus l'ourlet, **≈ 3 m**. La capuche se coupe dans le coin
laissé libre au-delà du bas (tissu plié : deux moitiés d'un coup). Doublure de capuche : 0,45 m.

## 1. Cape (×1, au pli au milieu dos)

1. O : centre du cercle (hors pièce).
2. N0, S, NB : encolure de rayon `#r_enc` à 270° (milieu devant), 315° (épaule, cran) et 0°
   (milieu dos, pli).
3. H0, HB : bas, rayon `#rayon`, à 270° et 0°.
4. Milieu devant N0 H0 (droit, le long de la lisière), milieu dos NB HB (pli).
5. Encolure N0 S NB et bas H0 HB : arcs de cercle (Bézier, poignées 4/3·tan(angle/4)·rayon,
   écart au cercle < 0,01 cm).

## 2. Capuche (×2 tissu, ×2 doublure)

Même construction que la capuche du poncho de bain, agrandie :
- cA cB = demi-encolure de la cape, cran cE à l'épaule ;
- cA cF = bord visage, `#haut_cap` ; cR à `#prof_cap` de cA, à mi-hauteur ;
- milieu dos cF–cR–cB : horizontal au sommet, vertical à l'arrière, rentrant vers la nuque.

## Coutures

1 cm à l'encolure et sur la capuche ; 3 cm au bord du milieu devant (rentré) ; 1,5 cm à l'ourlet
du bas (bas en arc : ourlet étroit) ; 0 au pli.

## Montage (rappel)

1. Suspendre la cape 24 h : le bas tombe en partie dans le biais et s'allonge. Égaliser le bas.
2. Assembler les deux moitiés de capuche au milieu dos, puis la doublure de même. Doublure et
   capuche endroit contre endroit au bord visage, retourner.
3. Monter la capuche sur l'encolure (cE sur le cran d'épaule S, milieux dos ensemble).
4. Rentrés du milieu devant, ourlet du bas, agrafe en cuir au milieu devant à l'encolure.

## Contrôles

`python3 outils/coherence/coherence.py cape --seamly` : encolure et bas sans angle (pli compris),
capuche sur encolure à 0,00 cm, crans en vis-à-vis, dans les six tailles ; calcul hors Seamly
identique à l'export Seamly Linux (0,0 mm).

## Questions ouvertes

1. Stature : le tableau homme donne 170 cm dans toutes les tailles. Longueur réelle à vérifier
   avec la hauteur nuque-sol de Thomas (sur mesure).
2. Longueur limitée par la laize 150 : accepter la mi-mollet, ou chercher du 160 cm.
3. Capuche : taille à vérifier à l'essayage (patron toile).
