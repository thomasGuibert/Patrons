"""Génère patrons/guetre.sm2d (guêtre lacée en cuir, ensemble médiéval).

Usage : python3 outils/guetre/build.py [patrons/guetre.sm2d]
Sur mesure : les tours et hauteurs sont des variables (valeurs de Thomas, 2026-12-02, prises
par-dessus un pantalon). Étapes et choix : patrons/guetre.etapes.md.

Une pièce à plat qui fait le tour de la jambe ; ses deux bords se lacent côté extérieur.
De gauche à droite : bord avant de la fente, devant, intérieur de la jambe, arrière, bord arrière.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bolero'))
from gen import Fichier

f = Fichier('../mesures/homme/T44.smms')
V = f.var
V('tour_haut', 40, "Tour du mollet en haut de la guêtre (par-dessus le pantalon)")
V('tour_cheville', 28, "Tour de cheville au plus fin (par-dessus le pantalon)")
V('tour_bas', 41, "Tour autour de la chaussure, au bout de ses lacets")
V('hauteur', 24, "Hauteur de la guêtre, du bas au haut")
V('h_cheville', 7, "Hauteur de la cheville au plus fin, depuis le bas")
V('aisance', 1, "Aisance au mollet et sur la chaussure : la guêtre se serre au laçage")
V('aisance_cheville', 6, "Aisance à la cheville : la guêtre ne colle pas, le cuir a la place de plisser (image de référence)")
V('ecart', 1.5, "Écart entre les deux bords lacés, pour pouvoir serrer")
V('demi_haut', '(#tour_haut+#aisance-#ecart)/2', "Demi-largeur en haut")
V('demi_cheville', '(#tour_cheville+#aisance_cheville-#ecart)/2', "Demi-largeur à la cheville")
V('demi_bas', '(#tour_bas+#aisance-#ecart)/2', "Demi-largeur en bas")
V('creux_avant', 2, "Le bas descend de 2 cm devant (cou-de-pied) et remonte de 2 cm derrière (talon)")

N = dict(notch=True)
b = f.bloc('Guêtre')
b.single('O', 0, 0, 'O : milieu du bas (intérieur de la jambe)')
b.end('L0', 'O', 180, '#demi_bas', 'L0 : bas du bord avant de la fente')
b.end('R0', 'O', 0, '#demi_bas', 'R0 : bas du bord arrière de la fente')
b.end('Mc', 'O', 90, '#h_cheville', '')
b.end('LA', 'Mc', 180, '#demi_cheville', 'LA : cheville, bord avant')
b.end('RA', 'Mc', 0, '#demi_cheville', 'RA : cheville, bord arrière')
b.end('Mh', 'O', 90, '#hauteur', 'Mh : milieu du haut', 'dashLine')
b.end('LT', 'Mh', 180, '#demi_haut', 'LT : haut du bord avant')
b.end('RT', 'Mh', 0, '#demi_haut', 'RT : haut du bord arrière')
b.ligne('LT', 'RT', 'solidLine')
b.end('Fa', 'O', 180, '#demi_bas/2', '')
b.end('F', 'Fa', 270, '#creux_avant', 'F : bas du devant, sur le cou-de-pied')
b.end('Ka', 'O', 0, '#demi_bas/2', '')
b.end('K', 'Ka', 90, '#creux_avant', 'K : bas de l\'arrière, au-dessus du talon')
b.along('T1', 'LT', 'RT', '#demi_haut/2', 'cran T1 : devant')
b.along('T2', 'LT', 'RT', '#demi_haut', 'cran T2 : intérieur de la jambe')
b.along('T3', 'LT', 'RT', '#demi_haut*3/2', 'cran T3 : arrière')
# bords lacés : rentrent à la cheville, s'évasent sur la chaussure (sablier)
b.chemin('bordAr', [('RT', '260', '0', '6'), ('RA', '270', '6', '2.5'), ('R0', '295', '3', '0')],
         'bord arrière de la fente : creusé à la cheville, évasé sur la chaussure')
b.chemin('bordAv', [('LT', '280', '0', '6'), ('LA', '270', '6', '2.5'), ('L0', '245', '3', '0')],
         'bord avant de la fente, symétrique')
b.chemin('bas', [('L0', '345', '0', '3.5'), ('F', '0', '4', '6'), ('K', '0', '6', '4'), ('R0', '345', '3.5', '0')],
         'bas : descend sur le cou-de-pied, remonte au-dessus du talon')
b.piece('Guêtre', [('p', 'LT', dict(sa=(0, 0))), ('p', 'T1', N), ('p', 'T2', N), ('p', 'T3', N),
                   ('p', 'RT', dict(sa=(0, 0))), ('cp', 'bordAr', 0), ('p', 'R0', dict(sa=(0, 0))),
                   ('cp', 'bas', 1), ('p', 'L0', dict(sa=(0, 0))), ('cp', 'bordAv', 1)],
        qte=2, couture=0,
        info=dict(data=(-12, -23.5), pinfo=(-12, -18.5), grain=(-8, -9, 16), grain_rot=0,
                  data_dim=(12, 4.4), pinfo_dim=(12, 4), matiere='Cuir',
                  lignes=('Paire en miroir. Bords francs, sans marge.', 'Flèche : sens qui s\'étire le moins.')))

with open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'patrons', 'guetre.sm2d'), 'w') as out:
    out.write(f.xml('GUÊTRE').replace('fil Bases chaîne et trame femme', 'fil Concevoir l\'ensemble médiéval').replace('T%size%', 'Sur mesure Thomas'))
