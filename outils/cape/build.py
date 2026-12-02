"""Génère patrons/cape.sm2d (cape en demi-cercle à capuche, ensemble médiéval).

Usage : python3 outils/cape/build.py [T44] [patrons/cape.sm2d]
Gamme homme (mesures/homme/T44 à T54). Étapes et choix : patrons/cape.etapes.md.
Modèle d'Atelier AT, pas tiré du livre ni du modèle du commerce vu par Thomas.

Demi-cercle sans couture au milieu dos : un dos au pli, deux devants (milieu devant en droit fil),
coutures de côté un peu en arrière des épaules. Les arcs de cercle sont des courbes de Bézier
(poignées 4/3·tan(angle/4)·rayon : écart au cercle < 0,01 cm).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bolero'))
from gen import Fichier

T = sys.argv[1] if len(sys.argv) > 1 else 'T44'
f = Fichier(f'../mesures/homme/{T}.smms')

# ---------------- variables (choix de modèle) ----------------
V = f.var
V('encolure', 'neck_circ+4', "Tour d'encolure de la cape : tour de cou + 4 cm, pour passer sur le col de la tunique")
V('r_enc', '#encolure/3.14159265', "Rayon d'encolure : en demi-cercle, l'encolure est un demi-tour de ce rayon")
V('longueur', 'height_neck_back-15', "Longueur de la cape au milieu dos : du cou à 15 cm du sol (au-dessus des bottines)")
V('rayon', '#r_enc+#longueur', "Rayon du bas de la cape")
V('a_dos', 25, "Demi-angle du dos (au pli) : 50° pour le dos entier, 2·rayon·sin 25° ≈ 130 cm de large")
V('a_dev', '90-#a_dos', "Angle d'un devant : 65°, rayon·sin 65° ≈ 139 cm de large (laize 150)")
V('a_epaule', 45, "Épaule : à mi-chemin du milieu devant au milieu dos, en angle")
V('cran_cote', 60, "Cran de côté, à 60 cm de l'encolure, pour coudre devant et dos sans décaler")
V('haut_cap', 'height*0.21+3', "Hauteur de capuche, de l'encolure au sommet : profonde, pour couvrir le front")
V('prof_cap', 'neck_circ*0.75+3', "Profondeur de capuche, du bord du visage à l'arrière de la tête")

COUTURE, OURLET, BORD = 1, 1.5, 3
N = dict(notch=True)
RAD = '0.0174532925'


def poignee(angle, r):
    """Longueur de poignée d'un arc de cercle de `angle` degrés et de rayon `r`."""
    return f'4/3*tan(({angle})/4*{RAD})*{r}'


def arc(b, nom, centre, p1, p2, a1, a2, r, src):
    """Arc de `p1` (angle a1) à `p2` (angle a2 > a1), sens trigonométrique, autour de `centre`."""
    return b.spl(nom, p1, p2, f'{a1}+90', poignee(f'{a2}-({a1})', r), f'{a2}-90', poignee(f'{a2}-({a1})', r), src)


b = f.bloc('Cape')

# ---- 1. Devant (x2), milieu devant en droit fil
b.single('O', 0, 0, 'O : centre du cercle (hors pièce)')
b.end('N0', 'O', 270, '#r_enc', 'N0 : encolure au milieu devant')
b.end('S', 'O', '270+#a_epaule', '#r_enc', 'S : encolure à l\'épaule (cran de capuche)')
b.end('N1', 'O', '270+#a_dev', '#r_enc', 'N1 : encolure à la couture de côté')
b.end('H0', 'O', 270, '#rayon', 'H0 : bas du milieu devant', 'dashLine')
b.end('H1', 'O', '270+#a_dev', '#rayon', 'H1 : bas de la couture de côté', 'dashLine')
b.ligne('N0', 'H0', 'solidLine')
b.ligne('N1', 'H1', 'solidLine')
b.along('Cr', 'N1', 'H1', '#cran_cote', 'Cr : cran de côté')
arc(b, 'encDev1', 'O', 'N0', 'S', 270, '270+#a_epaule', '#r_enc', 'encolure devant, du milieu à l\'épaule')
arc(b, 'encDev2', 'O', 'S', 'N1', '270+#a_epaule', '270+#a_dev', '#r_enc', 'encolure devant, de l\'épaule au côté')
arc(b, 'basDev', 'O', 'H0', 'H1', 270, '270+#a_dev', '#rayon', 'bas du devant')
b.piece('1. Devant', [('p', 'N0', dict(sa=(BORD, COUTURE))), ('c', 'encDev1', 0), ('p', 'S', N), ('c', 'encDev2', 0),
                       ('p', 'N1'), ('p', 'Cr', N), ('p', 'H1', dict(sa=(COUTURE, OURLET))), ('c', 'basDev', 1),
                       ('p', 'H0', dict(sa=(OURLET, BORD)))],
        qte=2, couture=COUTURE,
        info=dict(data=(6, 28), pinfo=(6, 36), grain=(40, 125, 60), data_dim=(26, 6), pinfo_dim=(22, 5),
                  matiere='Tissu', lignes=('Milieu devant en droit fil.', 'Bord du devant : rentré de 3 cm.')))

# ---- 2. Dos, au pli au milieu dos
b.single('Od', 180, 0, 'Od : centre du cercle (hors pièce)')
b.end('D0', 'Od', 270, '#r_enc', 'D0 : encolure au milieu dos (pli)')
b.end('D1', 'Od', '270+#a_dos', '#r_enc', 'D1 : encolure à la couture de côté')
b.end('DH0', 'Od', 270, '#rayon', 'DH0 : bas du milieu dos (pli)', 'dashLine')
b.end('DH1', 'Od', '270+#a_dos', '#rayon', 'DH1 : bas de la couture de côté', 'dashLine')
b.ligne('D0', 'DH0', 'dashLine')
b.ligne('D1', 'DH1', 'solidLine')
b.along('Crd', 'D1', 'DH1', '#cran_cote', 'Crd : cran de côté')
arc(b, 'encDos', 'Od', 'D0', 'D1', 270, '270+#a_dos', '#r_enc', 'encolure dos')
arc(b, 'basDos', 'Od', 'DH0', 'DH1', 270, '270+#a_dos', '#rayon', 'bas du dos')
b.piece('2. Dos', [('p', 'D0', dict(sa=(0, COUTURE))), ('c', 'encDos', 0), ('p', 'D1'), ('p', 'Crd', N),
                    ('p', 'DH1', dict(sa=(COUTURE, OURLET))), ('c', 'basDos', 1), ('p', 'DH0', dict(sa=(OURLET, 0)))],
        qte=1, pli=True, couture=COUTURE,
        info=dict(data=(183, 72), pinfo=(183, 80), grain=(195, 145, 50), data_dim=(26, 6), pinfo_dim=(22, 5),
                  matiere='Tissu, au pli', lignes=('Milieu dos au pli, en droit fil.',)))

# ---- 3. Capuche (x2 tissu, x2 doublure) ; son bas = demi-encolure de la cape
LONG = '#encolure/2'
b.single('cA', 270, 0, 'cA : bas du bord visage, au milieu devant')
b.end('cB', 'cA', 0, LONG, 'cA cB = demi-encolure de la cape, milieu dos en cB', 'solidLine')
b.end('cF', 'cA', 90, '#haut_cap', 'cA cF = bord visage, hauteur de capuche', 'solidLine')
b.end('cR0', 'cA', 0, '#prof_cap', '')
b.end('cR', 'cR0', 90, '#haut_cap*0.5', 'cR : arrière de la tête, profondeur de capuche')
b.along('cE', 'cA', 'cB', '#encolure/4', 'cran cE : épaule, au quart de l\'encolure depuis cA')
b.along('cC', 'cA', 'cB', '#encolure/2*#a_dev/90', 'cran cC : couture de côté de la cape')
b.chemin('cDos', [('cF', '0', '0', '#prof_cap*0.55'),
                  ('cR', '270', '#haut_cap*0.32', '#haut_cap*0.22'),
                  ('cB', '235', '(#prof_cap-' + LONG + ')*0.8+2', '0')],
         'milieu dos de capuche : horizontal au sommet, vertical à l\'arrière, rentrant vers la nuque')
b.piece('3. Capuche', [('p', 'cA'), ('p', 'cF'), ('cp', 'cDos', 0), ('p', 'cB'), ('p', 'cC', N), ('p', 'cE', N)],
        qte=2, couture=COUTURE,
        info=dict(data=(274, -30), pinfo=(274, -23.5), grain=(293, -12, 10), data_dim=(16, 4.4), pinfo_dim=(14, 4),
                  matiere='Tissu', lignes=('+ x2 Doublure',)))

with open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'patrons', 'cape.sm2d'), 'w') as out:
    out.write(f.xml('CAPE').replace('fil Bases chaîne et trame femme', 'fil Concevoir l\'ensemble médiéval'))
