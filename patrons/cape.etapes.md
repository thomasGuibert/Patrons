# Cape à capuche : étapes

Ensemble « médiéval » vu par Thomas sur un site marchand (fil « Concevoir l'ensemble médiéval »,
2026-12-01). Ce patron n'en est pas une copie : il est construit sur les mesures du tableau homme.

Généré par `outils/cape/build.py`. Gamme **homme**, tailles 44 à 54 (`mesures/homme/T*.smms`).
Matière : chaîne et trame, 300 à 450 g/m² (moleskine, drap de laine, laine bouillie) ; capuche
doublée. Dossier technique et gamme de montage : `patrons/cape.dossier.toml`.

## Historique

- 2026-12-02 : demi-cercle d'une seule pièce, au pli du milieu dos.
- 2026-12-19 (Thomas) : le demi-cercle ne ferme pas devant, une fois porté. Passage à un
  **trois-quarts de cercle en trois pièces** égales, coutures derrière les épaules, **1 m sous
  le cou**, dans une moleskine de 300 × 140 cm.
- 2026-12-19 (Thomas) : coutures sur le haut des épaules, d'abord dos 135° et devants 67,5° ;
  98 cm pour tenir dans 3 m. Plan de traçage ajouté.
- 2026-12-19 : comparée à la base corsage, la couture tombait 1,4 cm devant le point d'épaule
  (l'encolure devant est plus longue que le dos : 10,7 contre 8,2 en 44). Dos 117°, devants 76,5°.
- 2026-12-21 (Thomas) : arrondi à dos 120°, devants 75° (couture 0,4 cm devant le point d'épaule).
- 2026-12-21 : 97 cm, pour que toutes les tailles tiennent dans 3 m. Thomas : cou 41 sur la tunique
  (taille 46), tour d'épaules 120.

## Choix de modèle (à valider à l'essayage)

| Variable | Valeur (44) | Pourquoi |
| --- | --- | --- |
| `#encolure` | tour de cou + 4 = 42 | La cape passe sur le col officier de la tunique. |
| `#r_enc` | encolure / (1,5 π) = 8,9 | Trois-quarts de cercle : l'encolure fait les trois quarts d'un tour de ce rayon. |
| `#longueur` | 97 | Thomas voulait 1 m ; 97 est le plus long qui tient dans 3 m de 140 dans toutes les tailles (98 ne tient qu'en 44). |
| `#rayon` | `#r_enc` + `#longueur` = 106,9 | Rayon du bas. |
| `#haut_cap` | stature × 0,21 + 3 = 38,7 | Capuche profonde, qui couvre le front. |
| `#prof_cap` | tour de cou × 0,75 + 3 = 31,5 | Profondeur, du bord du visage à l'arrière de la tête. |

Découpe 75° + 120° + 75° à plat : une fois portée, les 270° à plat font 360° autour du cou.
Chaque devant porte 56 % de la demi-encolure, presque comme l'encolure devant de la base corsage (tome 2,
p. 64, appliquée aux mesures homme : devant 10,7, dos 8,2 en 44) : les coutures tombent **au point
d'épaule** à 0,4 cm près (76,5 + 117 la mettrait pile dessus ; 67,5 + 135 + 67,5 les mettait 1,4 cm devant ; 180 + 45 + 45, 5 cm devant.)

Épaules : le trois-quarts de cercle porté est un cône à 41° sous l'horizontale (cos 41,4° = 0,75),
plus pentu que l'épaule (≈ 20°) : la cape repose sur le bout des épaules et tombe de là. À 10 cm
sous la base du cou, son tour est de 2π(6,7 + 10/sin 41,4°×0,75) ≈ 113 cm, assez pour fermer sur
des épaules de 105-110 cm (le demi-cercle, cône à 60°, n'avait que ≈ 78 cm : il s'ouvrait devant).

Fermeture : broche ou agrafe au milieu devant, à l'encolure, sans croisure.

## Coupe

`outils/cape/plan_coupe.py <cape_pieces.svg> <laize> <longueur> <image>` place les pièces exportées
(lignes de coupe) en gardant leur droit fil et donne la longueur utilisée. Plan en 140 cm :
`patrons/cape.plan-coupe.png`.

- Une seule épaisseur, endroit dessus. **291 cm utilisés en 140 × 300 en 44, 294 en 54** (lisière de 1 cm),
  capuches comprises.
- Droit fil : les deux devants ont leur milieu devant le long d'une lisière (le second retourné).
  Le dos, large de 2 m, ne tient pas droit dans 140 : il est posé de biais, une couture d'épaule à
  15° du droit fil (flèche `grain_rot=105`, parallèle aux lisières sur le plan), son milieu dos à
  45°, plein biais. Il s'allongera plus au milieu dos qu'aux épaules : l'égalisation après
  24 h de suspension le rattrape.
- À 98 cm, ça ne tient plus à partir du 46 (le dos ne passe plus dans la laize avec son droit fil).
- **Tissu lavé avant la mesure** (coton) : il faut au moins 295 × 139 cm.
- **Sens du gratté** : le dos est tourné par rapport aux devants. Sur un tissu à sens (moleskine
  grattée, velours), vérifier la teinte dans les deux sens avant de couper.

## Plan de traçage

`outils/cape/plan_tracage.py <taille> <image>` dessine les deux portions de cercle cotées
(`patrons/cape.plan-tracage.png`, en 44), pour les tracer à la craie au mètre ruban tenu au centre
plutôt que d'imprimer 2 m² de patron : rayons de couture et de coupe, cordes de contrôle à 100 cm
du centre, droit fil (dos : 15° depuis une couture d'épaule), coutures. La capuche s'imprime (pièce 3).

Ancienne toile du demi-cercle (rayon d'encolure 13,4, plus longue) : elle peut servir au dos
seulement, centre abaissé d'environ 8 cm le long du milieu dos, pour que la nouvelle encolure, plus
petite, tombe dans le tissu jusqu'aux coutures d'épaule (7 cm suffisent au calcul, 1 cm de marge) ;
les devants sont à retracer.

## 1. Dos (×1)

1. O2 : centre du cercle (hors pièce).
2. DA, DM, DB : encolure de rayon `#r_enc` à 270°, 330° (milieu dos, cran) et 390°.
3. HA, HM, HB : bas, rayon `#rayon`, aux mêmes angles.
4. Coutures d'épaule DA HA et DB HB, droites. Encolure et bas : arcs de cercle (Bézier, poignées
   4/3·tan(angle/4)·rayon, écart au cercle < 0,01 cm).

## 2. Devant (×2, en miroir)

1. O : centre du cercle (hors pièce).
2. N0 (milieu devant, 270°), NS (couture d'épaule, 345°) à `#r_enc` ; H0, HS au bas.
3. Milieu devant N0 H0 et couture d'épaule NS HS, droits ; encolure et bas en arcs.

## 3. Capuche (×2 tissu, ×2 doublure)

- cA cB = demi-encolure de la cape ; cran cE à `#encolure` × 75/270 depuis cA, sur la couture d'épaule ;
  cB sur le cran du milieu dos DM.
- cA cF = bord visage, `#haut_cap` ; cR à `#prof_cap` de cA, à mi-hauteur ;
- milieu dos cF–cR–cB : horizontal au sommet, vertical à l'arrière, rentrant vers la nuque.

## Coutures

1 cm à l'encolure, aux coutures d'épaule et sur la capuche ; 3 cm au bord du milieu devant
(rentré 1 + 2) ; 2 cm à l'ourlet du bas (arrondi : ourlet étroit, ampleur résorbée à la vapeur).

## Montage

Gamme complète (pro et pas à pas) dans `patrons/cape.dossier.toml`. Choix tirés de la base de
connaissances de tailleur du projet :

- piqûre de soutien de l'encolure (en biais) avant tout assemblage, à 3 mm dans le surplus,
  directionnelle ;
- droit-fil thermocollant 10 mm sur les bords du devant ;
- coutures d'épaule ouvertes et **bordées** (biais de doublure) : la cape n'est pas doublée et
  son intérieur se voit quand on rejette un pan ;
- capuche montée, encolure couverte d'un biais (4 cm × encolure + 3) ;
- cape suspendue 24 h avant d'égaliser le bas (biais) ;
- presser sans glisser, sur l'envers et sur serviette éponge (tissu gratté), pattemouille ;
- contrôles : longueurs ± 5 mm, coutures en vis-à-vis ± 3 mm.

## Contrôles

`python3 outils/coherence/coherence.py cape --seamly` : encolure et bas sans angle au raccord
devant/dos, coutures d'épaule de même longueur, capuche sur encolure à 0,00 cm, crans en vis-à-vis,
dans les six tailles ; calcul hors Seamly identique à l'export Seamly Linux (0,0 mm).

## Questions ouvertes

1. Stature : le tableau homme donne 170 cm dans toutes les tailles ; la longueur est fixée à
   97 cm, à ajuster avec la hauteur nuque-sol réelle.
2. Teinte de la moleskine dans les deux sens (test de Thomas).
3. Capuche : taille à vérifier à l'essayage (toile).
