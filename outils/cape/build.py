"""Génère patrons/cape.sm2d (cape en demi-cercle à capuche, ensemble médiéval).

Usage : python3 outils/cape/build.py [T44] [patrons/cape.sm2d]
Gamme homme (mesures/homme/T44 à T54). Étapes et choix : patrons/cape.etapes.md.
Modèle d'Atelier AT, pas tiré du livre ni du modèle du commerce vu par Thomas.

Demi-cercle d'une seule pièce, sans aucune couture : quart de cercle au pli du milieu dos (tissu
plié dans la largeur), milieu devant le long de la lisière. La laize borne donc le rayon. Les arcs de cercle sont des courbes de Bézier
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
V('laize', 150, "Laize du tissu")
V('longueur', '(height_neck_back-15+#laize-#r_enc-6)/2-abs(height_neck_back-15-(#laize-#r_enc-6))/2', "Longueur au milieu dos : du cou à 15 cm du sol, au plus ce que la laize permet (rentré 3, ourlet 1,5, lisière 1,5)")
V('rayon', '#r_enc+#longueur', "Rayon du bas de la cape")
V('a_epaule', 45, "Épaule : à mi-chemin du milieu devant au milieu dos, en angle")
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

# ---- 1. Cape, d'une pièce : quart de cercle au pli du milieu dos (pli dans la largeur du tissu),
#      milieu devant le long de la lisière, en droit fil
b.single('O', 0, 0, 'O : centre du cercle (hors pièce)')
b.end('N0', 'O', 270, '#r_enc', 'N0 : encolure au milieu devant')
b.end('S', 'O', '270+#a_epaule', '#r_enc', 'S : encolure à l\'épaule (cran de capuche)')
b.end('NB', 'O', 0, '#r_enc', 'NB : encolure au milieu dos (pli)')
b.end('H0', 'O', 270, '#rayon', 'H0 : bas du milieu devant', 'dashLine')
b.end('HB', 'O', 0, '#rayon', 'HB : bas du milieu dos (pli)', 'dashLine')
b.ligne('N0', 'H0', 'solidLine')
b.ligne('NB', 'HB', 'dashLine')
arc(b, 'enc1', 'O', 'N0', 'S', 270, '270+#a_epaule', '#r_enc', 'encolure, du milieu devant à l\'épaule')
arc(b, 'enc2', 'O', 'S', 'NB', '270+#a_epaule', 360, '#r_enc', 'encolure, de l\'épaule au milieu dos')
arc(b, 'bas', 'O', 'H0', 'HB', 270, 360, '#rayon', 'bas de la cape')
b.piece('1. Cape', [('p', 'N0', dict(sa=(BORD, COUTURE))), ('c', 'enc1', 0), ('p', 'S', N), ('c', 'enc2', 0),
                     ('p', 'NB', dict(sa=(COUTURE, 0))), ('p', 'HB', dict(sa=(0, OURLET))), ('c', 'bas', 1),
                     ('p', 'H0', dict(sa=(OURLET, BORD)))],
        qte=1, pli=True, couture=COUTURE,
        info=dict(data=(6, 28), pinfo=(6, 36), grain=(20, 120, 60), data_dim=(30, 7), pinfo_dim=(22, 5),
                  matiere='Tissu, au pli', lignes=('Milieu dos au pli, pli dans la largeur.',
                                                   'Milieu devant le long de la lisière, droit fil.',
                                                   'Bord du devant : rentré de 3 cm.')))

# ---- 3. Capuche (x2 tissu, x2 doublure) ; son bas = demi-encolure de la cape
LONG = '#encolure/2'
b.single('cA', 170, 0, 'cA : bas du bord visage, au milieu devant')
b.end('cB', 'cA', 0, LONG, 'cA cB = demi-encolure de la cape, milieu dos en cB', 'solidLine')
b.end('cF', 'cA', 90, '#haut_cap', 'cA cF = bord visage, hauteur de capuche', 'solidLine')
b.end('cR0', 'cA', 0, '#prof_cap', '')
b.end('cR', 'cR0', 90, '#haut_cap*0.5', 'cR : arrière de la tête, profondeur de capuche')
b.along('cE', 'cA', 'cB', '#encolure/4', 'cran cE : épaule, au quart de l\'encolure depuis cA')
b.chemin('cDos', [('cF', '0', '0', '#prof_cap*0.55'),
                  ('cR', '270', '#haut_cap*0.32', '#haut_cap*0.22'),
                  ('cB', '235', '(#prof_cap-' + LONG + ')*0.8+2', '0')],
         'milieu dos de capuche : horizontal au sommet, vertical à l\'arrière, rentrant vers la nuque')
b.piece('2. Capuche', [('p', 'cA'), ('p', 'cF'), ('cp', 'cDos', 0), ('p', 'cB'), ('p', 'cE', N)],
        qte=2, couture=COUTURE,
        info=dict(data=(174, -30), pinfo=(174, -23.5), grain=(193, -12, 10), data_dim=(16, 4.4), pinfo_dim=(14, 4),
                  matiere='Tissu', lignes=('+ x2 Doublure',)))

with open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'patrons', 'cape.sm2d'), 'w') as out:
    out.write(f.xml('CAPE').replace('fil Bases chaîne et trame femme', 'fil Concevoir l\'ensemble médiéval'))
