# Cape à capuche : étapes

Ensemble « médiéval » vu par Thomas sur un site marchand (fil « Concevoir l'ensemble médiéval »,
2026-12-01). Ce patron n'en est pas une copie : il est construit sur les mesures du tableau homme.

Généré par `outils/cape/build.py`. Gamme **homme**, tailles 44 à 54 (`mesures/homme/T*.smms`).
Matière : chaîne et trame, 300 à 450 g/m² (moleskine, drap de laine, laine bouillie) ; capuche
doublée. Dossier technique et gamme de montage : `patrons/cape.dossier.toml`.

## Historique

- 2026-12-02 : demi-cercle d'une seule pièce, au pli du milieu dos.
- 2026-12-19 (Thomas) : le demi-cercle ne ferme pas devant, une fois porté. Passage à un
  **trois-quarts de cercle en trois pièces** (dos, deux côtés), coutures aux épaules, **1 m sous
  le cou**, dans une moleskine de 300 × 140 cm.

## Choix de modèle (à valider à l'essayage)

| Variable | Valeur (44) | Pourquoi |
| --- | --- | --- |
| `#encolure` | tour de cou + 4 = 42 | La cape passe sur le col officier de la tunique. |
| `#r_enc` | encolure / (1,5 π) = 8,9 | Trois-quarts de cercle : l'encolure fait les trois quarts d'un tour de ce rayon. |
| `#longueur` | 100 | Demande de Thomas : 1 m sous le cou, sous le genou. |
| `#rayon` | `#r_enc` + `#longueur` = 108,9 | Rayon du bas. |
| `#haut_cap` | stature × 0,21 + 3 = 38,7 | Capuche profonde, qui couvre le front. |
| `#prof_cap` | tour de cou × 0,75 + 3 = 31,5 | Profondeur, du bord du visage à l'arrière de la tête. |

Trois quarts de cercle égaux : chacun porte un tiers de l'encolure (14 cm en 44). Les coutures
tombent juste derrière le haut de l'épaule (au tiers de la demi-encolure depuis le milieu dos),
pas sur l'épaule même : des pièces inégales ne s'emboîteraient plus dans la laize. Un
trois-quarts suffit pour que les deux devants tombent bord à bord ; un cercle complet ne tient pas
dans 3 m à cette longueur.

Fermeture : broche ou agrafe au milieu devant, à l'encolure, sans croisure.

## Coupe

`outils/cape/plan_coupe.py <laize> <longueur> <cape_pieces.svg> <image>` place les pièces exportées
(lignes de coupe) et donne la longueur utilisée. Plan en 140 cm : `patrons/cape.plan-coupe.png`.

- Une seule épaisseur, endroit dessus. Les trois quarts de cercle tête-bêche : côté, dos retourné,
  côté retourné sur sa bissectrice (miroir). **291,5 cm utilisés en 140 × 300** (lisière de 1 cm),
  capuches comprises dans les chutes.
- Droit fil : le premier côté a son milieu devant le long de la lisière, le second en travers ; le
  dos a une couture d'épaule en droit fil. D'où le droit-fil thermocollant sur les deux bords du
  devant (même tenue des deux côtés).
- **Tissu lavé avant la mesure** (coton) : à 100 cm, il faut au moins 292 × 139 cm. Plus étroit,
  ça ne tient plus : en 136 de laize, 98 cm sans la capuche, 94 cm avec (essais du 2026-12-19). Le
  rétrécissement en largeur coûte plus que celui en longueur.
- **Sens du gratté** : les pièces tête-bêche sont tournées de 180°. Sur un tissu à sens (moleskine
  grattée, velours), vérifier la teinte dans les deux sens avant de couper.

## 1. Dos (×1)

1. O2 : centre du cercle (hors pièce).
2. DA, DM, DB : encolure de rayon `#r_enc` à 270°, 315° (milieu dos, cran) et 360°.
3. HA, HM, HB : bas, rayon `#rayon`, aux mêmes angles.
4. Coutures d'épaule DA HA et DB HB, droites. Encolure et bas : arcs de cercle (Bézier, poignées
   4/3·tan(angle/4)·rayon, écart au cercle < 0,01 cm).

## 2. Côté (×2, en miroir)

1. O : centre du cercle (hors pièce).
2. N0 (milieu devant, 270°), NS (couture d'épaule, 360°) à `#r_enc` ; H0, HS au bas.
3. Milieu devant N0 H0 et couture d'épaule NS HS, droits ; encolure et bas en arcs.

## 3. Capuche (×2 tissu, ×2 doublure)

- cA cB = demi-encolure de la cape ; cran cE à `#encolure`/3 depuis cA, sur la couture d'épaule ;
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
côté/dos, coutures d'épaule de même longueur, capuche sur encolure à 0,00 cm, crans en vis-à-vis,
dans les six tailles ; calcul hors Seamly identique à l'export Seamly Linux (0,0 mm).

## Questions ouvertes

1. Stature : le tableau homme donne 170 cm dans toutes les tailles ; la longueur est fixée à
   100 cm, à ajuster avec la hauteur nuque-sol réelle.
2. Teinte de la moleskine dans les deux sens (test de Thomas).
3. Capuche : taille à vérifier à l'essayage (toile).
