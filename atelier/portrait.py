# Portraits de dialogue nets : même modèle 3D que les personnages, cadré sur le buste.
import sys
from multiprocessing import get_context
import people
from kit import *
OUT = sys.argv[1]
def one(j):
    nm, L = j; s = S(); people.man(s, L, None); o, x = rig(s, 300, 340, 3, (0, .92), 1.0, 78, 12, 2.2, True); im = img(o); im.save(f'{OUT}/p/{nm}_f.webp', quality=92, method=6)
    if L.get('cus'): t = np.array(s.names + [0]); mm = x[..., 0].astype(int); q = np.where(mm >= 0, t[mm], 0); Image.fromarray((q * 40).astype(np.uint8), 'L').save(f'{OUT}/p/{nm}_fm.png', optimize=True)
    return im
P_ = [(n, L) for n, L in people.BOSS.items()] + [(f'style{i}', people.PAL(i)) for i in range(4)]
J = [((f'boss{i}' if i < 11 else ['grey', 'maelle', 'shop', 'nurse'][i - 11] if i < 15 else n), L) for i, (n, L) in enumerate(P_)]
if __name__ == '__main__':
    with get_context('fork').Pool(4) as P: sheet(P.map(one, J, 1), 7).save('/tmp/port.png')
