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
| `#longueur` | hauteur nuque − 15 = 139,4 | Du cou à 15 cm du sol, au-dessus des bottines. |
| `#rayon` | `#r_enc` + `#longueur` = 152,8 | Rayon du bas. |
| `#a_dos` | 25° (dos entier 50°) | Dos d'une pièce, sans couture au milieu (choix de Thomas), au pli. |
| `#a_dev` | 90 − 25 = 65° | Devant, milieu devant en droit fil. |
| `#a_epaule` | 45° | Épaule à mi-chemin, cran pour la capuche. |
| `#cran_cote` | 60 cm | Cran de côté pour coudre devant et dos sans décaler. |
| `#haut_cap` | stature × 0,21 + 3 = 38,7 | Capuche profonde, qui couvre le front. |
| `#prof_cap` | tour de cou × 0,75 + 3 = 31,5 | Profondeur, du bord du visage à l'arrière de la tête. |

Fermeture : une agrafe en cuir au milieu devant, à l'encolure. Les deux devants se touchent bord à
bord jusqu'en bas, sans croisure (choix de Thomas, 2026-12-02).

## Laize

Le dos et les devants sont des secteurs de cercle de 152,8 cm de rayon (en 44) :
- dos au pli : 65 cm de large sur le tissu plié, couture comprise ;
- devant, milieu devant en droit fil : rayon × sin 65° = 138,5 cm, **142,5 cm avec les coutures**.

Il faut donc une **laize de 150 cm**. En 140 cm, le devant ne passe pas : il faudrait une couture
de plus sur chaque devant, ou une cape plus courte.

Métrage estimé (laize 150) : deux devants tête-bêche ≈ 2,5 m, dos au pli ≈ 1,45 m avec la capuche
à côté, soit **≈ 4 m**, plus 0,45 m de doublure pour la capuche.

## 1. Devant (×2, milieu devant en droit fil)

1. O : centre du cercle (hors pièce).
2. N0, S, N1 : encolure de rayon `#r_enc` à 270°, 270° + 45° (épaule, cran) et 270° + 65° (côté).
3. H0, H1 : bas, rayon `#rayon`, à 270° et 270° + 65°.
4. Milieu devant N0 H0 (droit), côté N1 H1 (droit), cran Cr à 60 cm de N1.
5. Encolure N0 S N1 et bas H0 H1 : arcs de cercle (Bézier, poignées 4/3·tan(angle/4)·rayon).

## 2. Dos (au pli au milieu dos)

1. Od : centre du cercle (hors pièce).
2. D0, D1 : encolure à 270° (milieu dos, pli) et 270° + 25° (côté).
3. DH0, DH1 : bas. Côté D1 DH1, cran Crd à 60 cm de D1.
4. Encolure et bas : arcs de cercle.

## 3. Capuche (×2 tissu, ×2 doublure)

Même construction que la capuche du poncho de bain, agrandie :
- cA cB = demi-encolure de la cape ; crans cC (couture de côté, 15,2 cm de cA) et cE (épaule) ;
- cA cF = bord visage, `#haut_cap` ; cR à `#prof_cap` de cA, à mi-hauteur ;
- milieu dos cF–cR–cB : horizontal au sommet, vertical à l'arrière, rentrant vers la nuque.

## Coutures

1 cm partout ; 3 cm au bord du milieu devant (rentré) ; 1,5 cm à l'ourlet du bas (bas en arc :
ourlet étroit) ; 0 au pli.

## Montage (rappel)

1. Coudre les côtés (devant sur dos, crans Cr / Crd).
2. Suspendre la cape 24 h : le bas tombe en partie dans le biais et s'allonge. Égaliser le bas.
3. Assembler les deux moitiés de capuche au milieu dos, puis la doublure de même. Doublure et
   capuche endroit contre endroit au bord visage, retourner.
4. Monter la capuche sur l'encolure (crans cC sur la couture de côté, cE sur le cran d'épaule S).
5. Rentrés du milieu devant, ourlet du bas, agrafe en cuir au milieu devant à l'encolure.

## Contrôles

`python3 outils/coherence/coherence.py cape` : encolure et bas sans angle (raccord côté et pli),
côtés à 0,00 cm, capuche sur encolure à 0,00 cm, crans en vis-à-vis, dans les six tailles.
Avec `--seamly` : calcul hors Seamly identique à l'export Seamly Linux (0,0 mm).

## Questions ouvertes

1. Stature : le tableau homme donne 170 cm dans toutes les tailles. Si Thomas est plus grand, la
   cape est trop courte : prévoir sa hauteur nuque-sol (sur mesure).
2. Capuche : taille à vérifier à l'essayage (patron toile).
