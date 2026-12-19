"""Plan de coupe de la cape : les trois quarts de cercle tête-bêche et les deux moitiés de capuche,
sur une épaisseur de tissu. Lit les contours (ligne de coupe) exportés par Seamly2D.

Usage : python3 outils/cape/plan_coupe.py [laize] [longueur du coupon] [cape_pieces.svg] [image.png]
Affiche la longueur utilisée et si les capuches tiennent ; écrit l'image du plan.
"""
import sys, numpy as np
sys.path.insert(0,'.claude/skills/tracer-sm2d'); sys.path.insert(0,'.claude/skills/exporter-pdf')
import pdf_depuis_seamly as p
from dossier import contours
from matplotlib.path import Path
S=0.5; LAIZE=float(sys.argv[1]) if len(sys.argv)>1 else 140; LONGT=float(sys.argv[2]) if len(sys.argv)>2 else 300; LIS=1.0
pcs={pc['nom']:contours(pc)[1] for pc in p.lire_svg(sys.argv[3] if len(sys.argv)>3 else '/tmp/cl/svg/cape_pieces.svg')}
def mask(poly, rot=0, flip=False):
    a=np.array(poly)
    if flip: a[:,0]*=-1
    for _ in range(rot): a=np.c_[-a[:,1],a[:,0]]
    a-=a.min(0)
    w,h=(a.max(0)/S).astype(int)+2
    yy,xx=np.mgrid[0:h,0:w]; pts=np.c_[(xx.ravel()+.5)*S,(yy.ravel()+.5)*S]
    return Path(a).contains_points(pts).reshape(h,w), a
W,H=int(LONGT/S),int(LAIZE/S)
def free(occ,m,x,y):
    h,w=m.shape
    if x<0 or y<0 or x+w>W or y+h>H: return False
    return not (occ[y:y+h,x:x+w]&m).any()
lab=None
def put(occ,m,x,y,k=0):
    h,w=m.shape; occ[y:y+h,x:x+w]|=m
    if lab is not None: lab[y:y+h,x:x+w][m]=k
l=int(LIS/S)
occ=np.zeros((H,W),bool); occ[:l]=True; occ[H-l:]=True
lab=np.zeros((H,W),int)
cote=[k for k in pcs if 'Côté' in k][0]; dos=[k for k in pcs if 'Dos' in k][0]; cap=[k for k in pcs if 'Capuche' in k][0]
place=[]
# A1 : côté, coin du cercle en bas à gauche (y vers le bas : coin en haut à gauche dans le tableau = lisière 1)
def orient_corner(poly, corner):
    # essaie les 8 orientations, garde celle dont le coin du cercle (point le plus proche de O) est au coin voulu
    best=None
    for flip in (False,True):
        for rot in range(4):
            m,a=mask(poly,rot,flip)
            hh,ww=m.shape
            # coin vide (centre du cercle) : la case du coin voulu est vide et les deux bords droits la touchent
            cy,cx={'hg':(hh-1,ww-1),'hd':(hh-1,0),'bg':(0,ww-1),'bd':(0,0)}[corner]  # coin opposé, vide
            # densité près du coin
            sub=m[max(cy-40,0):cy+40, max(cx-40,0):cx+40]
            score=-sub.sum()
            if best is None or score>best[0]: best=(score,m,rot,flip)
    return best[1],best[2],best[3]
m1,_,_=orient_corner(pcs[cote],'hg'); put(occ,m1,0,l,1); place.append((cote,0,l))
mB,_,_=orient_corner(pcs[dos],'bd')
x=next(x for x in range(0,W) if free(occ,mB,x,H-l-mB.shape[0])); put(occ,mB,x,H-l-mB.shape[0],2); place.append((dos,x,H-l-mB.shape[0]))
xb=x+mB.shape[1]
m3=m1.T  # second côté : le premier retourné sur sa bissectrice (miroir), même encombrement, milieu devant en travers
x=next((x for x in range(0,W) if free(occ,m3,x,l)),None)
if x is None: x=W
fin=max(xb, x+m3.shape[1])*S
print('trois quarts de cercle : %.1f cm de long' % fin)
if x+m3.shape[1]>W: print('NE TIENT PAS'); sys.exit()
put(occ,m3,x,l,3); place.append((cote+' (miroir)',x,l))
ok=0
for k in range(2):
    done=False
    for rot in (1,3):        # droit fil de la capuche (bord visage) dans la longueur du coupon
        for flip in ((False,) if k==0 else (True,)):   # une capuche et sa symétrique
            mc,_=mask(pcs[cap],rot,flip)
            for xx in range(0,W,2):
                for yy in range(0,H,2):
                    if free(occ,mc,xx,yy):
                        put(occ,mc,xx,yy,4+k); place.append((cap,xx,yy)); done=True; break
                if done: break
            if done: break
        if done: break
    ok+=done
print('capuches placées :', ok, '/ 2')
for n,x,y in place: print(n, x*S, y*S)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
noms={1:'2. Côté\n(milieu devant\nle long de la lisière)',2:'1. Dos',3:'2. Côté, en miroir\n(milieu devant\nen travers)',4:'3. Capuche',5:'3. Capuche\nen miroir'}
fig,ax=plt.subplots(figsize=(13,6.6))
ax.imshow(lab,origin='upper',extent=(0,LONGT,LAIZE,0),cmap=ListedColormap(['#fbf8f1','#c9d6bf','#b8c9d6','#c9d6bf','#e3c9b8','#e3c9b8']),vmin=0,vmax=5,interpolation='nearest')
ax.contour(np.arange(W)*S+S/2,np.arange(H)*S+S/2,lab,levels=[0.5,1.5,2.5,3.5,4.5],colors='#222',linewidths=0.8)
for k,t in noms.items():
    ys,xs=np.nonzero(lab==k)
    if len(xs): ax.text(xs.mean()*S,ys.mean()*S,t,ha='center',va='center',fontsize=9)
ax.add_patch(plt.Rectangle((0,0),LONGT,LAIZE,fill=False,lw=1.5))
ax.annotate('',xy=(45,128),xytext=(10,128),arrowprops=dict(arrowstyle='<->'))
ax.text(27,124,'droit fil',ha='center',fontsize=8)
ax.set_xlabel('longueur du coupon (cm), %.0f cm utilisés' % (max(np.nonzero(lab.any(0))[0])*S+S))
ax.set_ylabel('laize (cm), lisières en haut et en bas')
ax.set_title('Cape : plan de coupe, tissu à plat sur une épaisseur, endroit dessus')
plt.tight_layout(); plt.savefig(sys.argv[4] if len(sys.argv)>4 else '/tmp/cl/plan.png',dpi=110)
