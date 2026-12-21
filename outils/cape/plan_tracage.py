"""Plan de traçage de la cape : les cotes pour tracer le dos et les devants directement sur le tissu,
au compas à ficelle, sans imprimer le patron. Valeurs tirées des variables de outils/cape/build.py.

Usage : python3 outils/cape/plan_tracage.py [T44] [image.png] [longueur, pour un tracé personnel]
"""
import math, os, re, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

RACINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
T = sys.argv[1] if len(sys.argv) > 1 else 'T44'
sortie = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RACINE, 'patrons', 'cape.plan-tracage.png')
build = open(os.path.join(RACINE, 'outils', 'cape', 'build.py'), encoding='utf-8').read()
smms = open(os.path.join(RACINE, 'mesures', 'homme', T + '.smms'), encoding='utf-8').read()
cou = float(re.search(r'<m base="([-\d.]+)"[^>]*name="neck_circ"', smms).group(1))
L = float(sys.argv[3]) if len(sys.argv) > 3 else float(re.search(r"V\('longueur', ([\d.]+),", build).group(1))
A = float(re.search(r'^A = ([\d.]+)', build, re.M).group(1))
COUTURE, OURLET, BORD = (float(x) for x in re.search(r'COUTURE, OURLET, BORD = ([\d.]+), ([\d.]+), ([\d.]+)', build).groups())
D = 270 - 2 * A
# Dos posé de biais (grain_rot du .sm2d, choisi par plan_coupe.py) : écart à la couture d'épaule DA (270°)
FIL_DOS = float(re.search(r'grain_rot=([\d.]+)', build).group(1)) % 180 - 90
enc = cou + 4
r = enc / (1.5 * math.pi)
R = r + L
corde = lambda ang, rr=100: 2 * rr * math.sin(math.radians(ang) / 2)
c = lambda v: ('%.1f' % v).replace('.', ',')

fig, axes = plt.subplots(1, 2, figsize=(14, 7.6), gridspec_kw=dict(width_ratios=[1.25, 1]))


def secteur(ax, ang, titre, bords, crans, fil=None):
    """Secteur de `ang` degrés, ouvert vers le bas, centre O en haut."""
    a0, a1 = -90 - ang / 2, -90 + ang / 2
    t = [math.radians(a0 + (a1 - a0) * k / 60) for k in range(61)]
    for rr, st, lw in ((r, '-', 1.6), (R, '-', 1.6), (r - COUTURE, '--', .8), (R + OURLET, '--', .8)):
        ax.plot([rr * math.cos(x) for x in t], [rr * math.sin(x) for x in t], st, color='#222', lw=lw)
    for a, (nomb, marge) in zip((a0, a1), bords):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        n = (-u[1], u[0]) if a == a1 else (u[1], -u[0])
        ax.plot([0, R * u[0]], [0, R * u[1]], ':', color='#999', lw=.8)
        ax.plot([r * u[0], R * u[0]], [r * u[1], R * u[1]], '-', color='#222', lw=1.6)
        ax.plot([r * u[0] + marge * n[0], R * u[0] + marge * n[0]], [r * u[1] + marge * n[1], R * u[1] + marge * n[1]], '--', color='#222', lw=.8)
        m = (R * .45 * u[0] + (marge + 14) * n[0], R * .45 * u[1] + (marge + 14) * n[1])
        ax.text(*m, '%s\nmarge %s cm' % (nomb, c(marge)), ha='center', va='center', fontsize=8.5)
    for a, txt in crans:
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        ax.plot([0, R * u[0]], [0, R * u[1]], ':', color='#a33', lw=.8)
        ax.text(R * .86 * u[0] + 2, R * .86 * u[1], txt, color='#a33', fontsize=8.5, ha='left')
    if fil is not None:  # droit fil : angle depuis le premier bord, texte
        da, txt, k = fil
        u = (math.cos(math.radians(a0 + da)), math.sin(math.radians(a0 + da)))
        d = 6 if da == 0 else 0  # sur un bord : flèche décalée vers l'intérieur
        o = (-u[1] * d, u[0] * d)
        ax.annotate('', xy=(R * .9 * u[0] + o[0], R * .9 * u[1] + o[1]), xytext=(r * 2 * u[0] + o[0], r * 2 * u[1] + o[1]),
                    arrowprops=dict(arrowstyle='<|-|>', color='#2a7a2a', lw=1.3))
        ax.text(R * k * u[0] + 5 + o[0], R * k * u[1] + o[1], txt, color='#2a7a2a', fontsize=8.5, ha='left', va='top')
    # corde de contrôle à 100 cm
    p0 = (100 * math.cos(math.radians(a0)), 100 * math.sin(math.radians(a0)))
    p1 = (100 * math.cos(math.radians(a1)), 100 * math.sin(math.radians(a1)))
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], '-', color='#1f3a93', lw=1)
    ax.text((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + 2, 'corde à 100 cm de O : %s cm' % c(corde(ang)), color='#1f3a93', ha='center', fontsize=8)
    ax.plot(0, 0, 'o', color='#222')
    ax.text(0, 3, 'O', ha='center', fontsize=10)
    ax.set_title(titre, fontsize=12)
    ax.set_aspect('equal'); ax.axis('off')


secteur(axes[0], D, '1. Dos (×1) : %s°' % c(D), (('couture d\'épaule', COUTURE), ('couture d\'épaule', COUTURE)),
        [(-90, 'milieu dos (cran)\nà 100 cm de O, il est à %s cm\nde chaque bord à 100 cm' % c(corde(D / 2)))],
        fil=(FIL_DOS, 'droit fil, parallèle aux lisières :\n%s° depuis la couture d\'épaule ;\nà 100 cm de O, %s cm\nde la couture à 100 cm' % (c(FIL_DOS), c(corde(FIL_DOS))), .75))
secteur(axes[1], A, '2. Devant (×2, le second en miroir) : %s°' % c(A), (('milieu devant (rentré)', BORD), ('couture d\'épaule', COUTURE)), [],
        fil=(0, 'droit fil :\nmilieu devant\nle long de la lisière', .5))
fig.suptitle('Cape, taille %s, %s cm sous le cou : plan de traçage sur le tissu' % (T[1:], c(L)), fontsize=14)
fig.text(0.5, 0.035,
         'Trait plein : ligne de couture. Tirets : ligne de coupe. Depuis O, au compas à ficelle : encolure %s cm (coupe %s), bas %s cm (coupe %s, ourlet compris).\n'
         'Tracer d\'abord les deux bords droits depuis O, en vérifiant l\'ouverture par la corde à 100 cm, puis les deux arcs ; ajouter enfin les marges des bords droits en parallèle.\n'
         'Capuche : imprimer la pièce 3 du patron.' % (c(r), c(r - COUTURE), c(R), c(R + OURLET)),
         ha='center', fontsize=9)
plt.savefig(sortie, dpi=110)
print(sortie)
