"""Plan de coupe de la cape, sur une épaisseur de tissu : dos, deux devants (le second en miroir),
deux moitiés de capuche (une en miroir). Lit les lignes de coupe exportées par Seamly2D et le droit-fil
de chaque pièce dans le .sm2d, puis cherche le placement le plus court : chaque pièce garde son
droit-fil dans la longueur du tissu (retournée bout pour bout au besoin) ; le second devant peut aussi
se poser droit-fil en travers (--travers).

Usage : python3 outils/cape/plan_coupe.py <cape_pieces.svg> <laize> <longueur du coupon> <image.png> [--travers]
Affiche la longueur utilisée et écrit l'image du plan.
"""
import os, re, sys
import numpy as np
from matplotlib.path import Path

RACINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, os.path.join(RACINE, '.claude', 'skills', 'tracer-sm2d'))
sys.path.insert(0, os.path.join(RACINE, '.claude', 'skills', 'exporter-pdf'))
import pdf_depuis_seamly as p  # noqa: E402
from dossier import contours  # noqa: E402

S = 1.0          # cm par case
LIS = 1          # lisière perdue de chaque côté, en cases

svg, laize, longueur, image = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
travers = '--travers' in sys.argv
dos_libre = '--dos-libre' in sys.argv   # dos posé de biais : seul le devant garde son droit-fil
pcs = {pc['nom']: contours(pc)[1] for pc in p.lire_svg(svg)}
sm2d = open(os.path.join(RACINE, 'patrons', 'cape.sm2d'), encoding='utf-8').read()
grain = {n: float(r) for n, r in re.findall(r'<piece [^>]*name="([^"]+)".*?<grainline [^>]*rotation="([-\d.]+)"', sm2d, re.S)}


def nom(k):
    return next(n for n in pcs if k in n)


def angles(n, flip, en_travers=False):
    """Rotations (degrés) qui couchent le droit-fil de la pièce dans la longueur du tissu."""
    g = np.radians(grain[n] + (90 if en_travers else 0))
    v = np.array([np.cos(-g), np.sin(-g)])        # le .svg a l'axe des y vers le bas
    if flip:
        v[0] = -v[0]
    t = -np.degrees(np.arctan2(v[1], v[0]))
    return (t % 360, (t + 180) % 360)


cache = {}


def masque(n, ang, flip):
    k = (n, round(ang, 3), flip)
    if k not in cache:
        a = np.array(pcs[n], float)
        a -= a.mean(0)
        if flip:
            a[:, 0] *= -1
        t = np.radians(ang)
        a = a @ np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]).T
        a -= a.min(0)
        w, h = (a.max(0) / S).astype(int) + 2
        yy, xx = np.mgrid[0:h, 0:w]
        cache[k] = Path(a).contains_points(np.c_[(xx.ravel() + .5) * S, (yy.ravel() + .5) * S]).reshape(h, w).astype(float)
    return cache[k]


H, W = int(laize / S), int(longueur / S) + 300


def correlation(occ, m):
    """Recouvrement de m posé en chaque (y, x) : 0 là où la pièce tient."""
    fh, fw = occ.shape[0] + m.shape[0], occ.shape[1] + m.shape[1]
    c = np.fft.irfft2(np.fft.rfft2(occ, (fh, fw)) * np.conj(np.fft.rfft2(m, (fh, fw))), (fh, fw))
    return c[:occ.shape[0] - m.shape[0] + 1, :occ.shape[1] - m.shape[1] + 1]


def poser(occ, n, choix):
    """Placement le plus à gauche (puis le plus haut) parmi les (angle, miroir) permis."""
    best = None
    for ang, flip in choix:
        m = masque(n, ang, flip)
        h, w = m.shape
        if h > H:
            continue
        ok = np.argwhere(correlation(occ, m) < 0.5)
        if not len(ok):
            continue
        j = np.lexsort((ok[:, 0], ok[:, 1] + w))[0]
        y, x = ok[j]
        if best is None or x + w < best[0]:
            best = (x + w, x, y, ang, flip, m)
    return best


dos, devant, cap = nom('Dos'), nom('Devant'), nom('Capuche')
choix_dos = ([(a, f) for f in (False, True) for a in range(0, 360, 5)] if dos_libre else
             [(a, f) for f in (False, True) for a in angles(dos, f)])
choix_dev1 = [(a, False) for a in angles(devant, False)]
choix_dev2 = [(a, True) for a in angles(devant, True)] + ([(a, True) for a in angles(devant, True, True)] if travers else [])
choix_cap = lambda f: [(a, f) for a in angles(cap, f)]
meilleur = None
for ordre in ((dos, devant, devant), (devant, dos, devant), (devant, devant, dos)):
    occ = np.zeros((H, W)); occ[:LIS] = 1; occ[H - LIS:] = 1
    lab = np.zeros((H, W), int)
    fin, vus = 0, 0
    pose = []
    for k, n in enumerate(ordre, 1):
        if n == dos:
            ch = choix_dos
        else:
            ch = choix_dev1 if vus == 0 else choix_dev2
            vus += 1
        r = poser(occ, n, ch)
        if r is None:
            fin = 1e9; break
        sc, x, y, ang, flip, m = r
        h, w = m.shape
        occ[y:y + h, x:x + w] += m; lab[y:y + h, x:x + w][m > 0] = k
        fin = max(fin, sc); pose.append((n, ang, flip))
    if meilleur is None or fin < meilleur[0]:
        meilleur = (fin, occ, lab, ordre, pose)
fin, occ, lab, ordre, pose = meilleur
for n, ang, flip in pose:
    print('  %s : tourné de %.1f°%s' % (n, ang, ', patron retourné' if flip else ''))
print('dos et devants : %.1f cm' % (fin * S))
for k, f in enumerate((False, True), 4):
    r = poser(occ, cap, choix_cap(f))
    if r is None:
        print('capuche : ne tient pas'); continue
    sc, x, y, ang, flip, m = r
    h, w = m.shape
    occ[y:y + h, x:x + w] += m; lab[y:y + h, x:x + w][m > 0] = k
    fin = max(fin, sc)
print('avec la capuche : %.1f cm (coupon de %.0f cm : %s)' % (fin * S, longueur, 'tient' if fin * S <= longueur else 'NE TIENT PAS'))

import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402
if fin >= 1e8:
    sys.exit(1)
L = max(longueur, fin * S)
noms = {}
vus = 0
for k, n in enumerate(ordre, 1):
    if n == dos:
        noms[k] = '1. Dos'
    else:
        noms[k] = '2. Devant' if vus == 0 else '2. Devant\n(patron retourné)'
        vus += 1
noms.update({4: '3. Capuche', 5: '3. Capuche\n(patron retourné)'})
fig, ax = plt.subplots(figsize=(13, 6.6))
ax.imshow(lab[:, :int(L / S)], origin='upper', extent=(0, L, laize, 0), interpolation='nearest', vmin=0, vmax=5,
          cmap=ListedColormap(['#fbf8f1', '#c9d6bf', '#b8c9d6', '#c9d6bf', '#e3c9b8', '#e3c9b8']))
ax.contour(np.arange(int(L / S)) * S + S / 2, np.arange(H) * S + S / 2, lab[:, :int(L / S)], levels=[.5, 1.5, 2.5, 3.5, 4.5], colors='#222', linewidths=.8)
for k, t in noms.items():
    ys, xs = np.nonzero(lab == k)
    if len(xs):
        ax.text(xs.mean() * S, ys.mean() * S, t, ha='center', va='center', fontsize=9)
ax.add_patch(plt.Rectangle((0, 0), longueur, laize, fill=False, lw=1.5, color='#a33'))
ax.text(longueur, -2, 'fin du coupon', ha='right', fontsize=8, color='#a33')
ax.set_xlabel('longueur (cm) : %.0f cm utilisés ; droit-fil de chaque pièce dans la longueur' % (fin * S))
ax.set_ylabel('laize (cm), lisières en haut et en bas')
ax.set_title('Cape : plan de coupe, tissu à plat sur une épaisseur, endroit dessus')
plt.tight_layout()
plt.savefig(image, dpi=110)
