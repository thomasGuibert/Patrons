"""Génère patrons/cape.sm2d (cape en trois-quarts de cercle à capuche, ensemble médiéval).

Usage : python3 outils/cape/build.py [T44] [patrons/cape.sm2d]
Gamme homme (mesures/homme/T44 à T54). Étapes et choix : patrons/cape.etapes.md.
Modèle d'Atelier AT, pas tiré du livre ni du modèle du commerce vu par Thomas.

Trois-quarts de cercle en trois pièces : dos de 120°, deux devants de 75°, coutures au point
d'épaule, 97 cm sous le cou ; les deux devants tombent bord à bord. Les pièces tiennent dans 3 m de
tissu en 140 (plan de coupe : outils/cape/plan_coupe.py, patrons/cape.etapes.md). Les arcs de cercle sont des courbes
de Bézier (poignées 4/3·tan(angle/4)·rayon : écart au cercle < 0,01 cm).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bolero'))
from gen import Fichier

T = sys.argv[1] if len(sys.argv) > 1 else 'T44'
f = Fichier(f'../mesures/homme/{T}.smms')

# ---------------- variables (choix de modèle)
V = f.var
V('encolure', 'neck_circ+4', "Tour d'encolure de la cape : tour de cou + 4 cm, pour passer sur le col de la tunique")
V('r_enc', '#encolure/(1.5*3.14159265)', "Rayon d'encolure : en trois-quarts de cercle, l'encolure fait les trois quarts d'un tour de ce rayon")
V('longueur', 97, "Longueur, de l'encolure au bas : 1 m demandé par Thomas (2026-12-19), 97 pour tenir dans 3 m de 140 dans toutes les tailles (98 ne tient qu'en 44)")
V('rayon', '#r_enc+#longueur', "Rayon du bas de la cape")
V('haut_cap', 'height*0.21+3', "Hauteur de capuche, de l'encolure au sommet : profonde, pour couvrir le front")
V('prof_cap', 'neck_circ*0.75+3', "Profondeur de capuche, du bord du visage à l'arrière de la tête")

COUTURE, OURLET, BORD = 1, 2, 3
# Angles à plat (les 270° du trois-quarts font le tour du cou) : chaque devant porte 57 % de la
# demi-encolure, comme la base corsage (encolure devant plus creusée que le dos) ; la couture tombe
# au point d'épaule (comparaison du 2026-12-19 ; 67,5 / 135 la mettait 1,4 cm devant). Arrondi à
# 120 / 75 par Thomas (2026-12-21) : 0,4 cm devant le point, plus simple à tracer.
A = 75            # devant : dos de 120° (Thomas, 2026-12-21), couture 0,4 cm devant le point d'épaule de la base corsage
D = 270 - 2 * A   # dos, 120
N = dict(notch=True)
RAD = '0.0174532925'


def poignee(angle, r):
    """Longueur de poignée d'un arc de cercle de `angle` degrés et de rayon `r`."""
    return f'4/3*tan(({angle})/4*{RAD})*{r}'


def arc(b, nom, p1, p2, a1, a2, r, src):
    """Arc de `p1` (angle a1) à `p2` (angle a2 > a1), sens trigonométrique."""
    return b.spl(nom, p1, p2, f'{a1}+90', poignee(f'{a2}-({a1})', r), f'{a2}-90', poignee(f'{a2}-({a1})', r), src)


b = f.bloc('Cape')

# Trois-quarts de cercle en trois pièces : devant droit (A), dos (D), devant gauche (A).

# ---- 1. Dos (x1) : secteur de D degrés, milieu dos sur la bissectrice
b.single('O2', 160, 0, 'O2 : centre du cercle du dos (hors pièce)')
b.end('DA', 'O2', 270, '#r_enc', 'DA : encolure, couture d\'épaule')
b.end('DM', 'O2', 270+D/2, '#r_enc', 'DM : encolure au milieu dos (cran)')
b.end('DB', 'O2', 270+D, '#r_enc', 'DB : encolure, autre couture d\'épaule')
b.end('HA', 'O2', 270, '#rayon', 'HA : bas, couture d\'épaule', 'dashLine')
b.end('HM', 'O2', 270+D/2, '#rayon', 'HM : bas au milieu dos (cran)', 'dashLine')
b.end('HB', 'O2', 270+D, '#rayon', 'HB : bas, autre couture d\'épaule', 'dashLine')
b.ligne('DA', 'HA', 'solidLine')
b.ligne('DB', 'HB', 'solidLine')
b.ligne('DM', 'HM', 'dashLine')
arc(b, 'dEnc1', 'DA', 'DM', 270, 270 + D / 2, '#r_enc', 'encolure du dos, première moitié')
arc(b, 'dEnc2', 'DM', 'DB', 270 + D / 2, 270 + D, '#r_enc', 'encolure du dos, seconde moitié')
arc(b, 'dBas1', 'HA', 'HM', 270, 270 + D / 2, '#rayon', 'bas du dos, première moitié')
arc(b, 'dBas2', 'HM', 'HB', 270 + D / 2, 270 + D, '#rayon', 'bas du dos, seconde moitié')
b.piece('1. Dos', [('p', 'DA', dict(sa=(COUTURE, COUTURE))), ('c', 'dEnc1', 0), ('p', 'DM', N), ('c', 'dEnc2', 0),
                   ('p', 'DB', dict(sa=(COUTURE, COUTURE))), ('p', 'HB', dict(sa=(COUTURE, OURLET))), ('c', 'dBas2', 1),
                   ('p', 'HM'), ('c', 'dBas1', 1), ('p', 'HA', dict(sa=(OURLET, COUTURE)))],
        qte=1, couture=COUTURE,
        info=dict(data=(172, 18), pinfo=(172, 26), grain=(185, 60, 30), grain_rot=105, data_dim=(28, 6.5), pinfo_dim=(22, 5),
                  matiere='Tissu', lignes=('Milieu dos au cran DM.', 'Droit fil : suivre la flèche (plan de coupe).')))

# ---- 2. Devant (x2, en miroir) : du milieu devant (lisière, droit fil) à la couture d'épaule
b.single('O', 0, 0, 'O : centre du cercle du côté (hors pièce)')
b.end('N0', 'O', 270, '#r_enc', 'N0 : encolure au milieu devant')
b.end('NS', 'O', 270 + A, '#r_enc', 'NS : encolure, couture d\'épaule (haut de l\'épaule)')
b.end('H0', 'O', 270, '#rayon', 'H0 : bas du milieu devant', 'dashLine')
b.end('HS', 'O', 270 + A, '#rayon', 'HS : bas, couture d\'épaule', 'dashLine')
b.ligne('N0', 'H0', 'solidLine')
b.ligne('NS', 'HS', 'solidLine')
arc(b, 'enc', 'N0', 'NS', 270, 270 + A, '#r_enc', 'encolure du côté')
arc(b, 'bas', 'H0', 'HS', 270, 270 + A, '#rayon', 'bas du côté')
b.piece('2. Devant', [('p', 'N0', dict(sa=(BORD, COUTURE))), ('c', 'enc', 0), ('p', 'NS', dict(sa=(COUTURE, COUTURE))),
                    ('p', 'HS', dict(sa=(COUTURE, OURLET))), ('c', 'bas', 1), ('p', 'H0', dict(sa=(OURLET, BORD)))],
        qte=2, couture=COUTURE,
        info=dict(data=(12, 18), pinfo=(12, 26), grain=(15, 75, 20), data_dim=(28, 6.5), pinfo_dim=(22, 5),
                  matiere='Tissu', lignes=('Paire en miroir.', 'Milieu devant (N0 H0) en droit fil, rentré de 3 cm.')))

# ---- 3. Capuche (x2 tissu, x2 doublure) ; son bas = demi-encolure de la cape
LONG = '#encolure/2'
b.single('cA', 320, 0, 'cA : bas du bord visage, au milieu devant')
b.end('cB', 'cA', 0, LONG, 'cA cB = demi-encolure de la cape, milieu dos en cB', 'solidLine')
b.end('cF', 'cA', 90, '#haut_cap', 'cA cF = bord visage, hauteur de capuche', 'solidLine')
b.end('cR0', 'cA', 0, '#prof_cap', '')
b.end('cR', 'cR0', 90, '#haut_cap*0.5', 'cR : arrière de la tête, profondeur de capuche')
b.along('cE', 'cA', 'cB', f'#encolure*{A}/270', 'cran cE : couture d\'épaule, à 75/270 de l\'encolure depuis cA')
b.chemin('cDos', [('cF', '0', '0', '#prof_cap*0.55'),
                  ('cR', '270', '#haut_cap*0.32', '#haut_cap*0.22'),
                  ('cB', '235', '(#prof_cap-' + LONG + ')*0.8+2', '0')],
         'milieu dos de capuche : horizontal au sommet, vertical à l\'arrière, rentrant vers la nuque')
b.piece('3. Capuche', [('p', 'cA'), ('p', 'cF'), ('cp', 'cDos', 0), ('p', 'cB'), ('p', 'cE', N)],
        qte=2, couture=COUTURE,
        info=dict(data=(324, -30), pinfo=(324, -23.5), grain=(343, -12, 10), data_dim=(16, 4.4), pinfo_dim=(14, 4),
                  matiere='Tissu', lignes=('+ x2 Doublure',)))

with open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'patrons', 'cape.sm2d'), 'w') as out:
    out.write(f.xml('CAPE').replace('fil Bases chaîne et trame femme', 'fil Concevoir l\'ensemble médiéval'))
