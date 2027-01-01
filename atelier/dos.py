# Créatures vues de dos, pour le combat face à face. Usage : python3 dos.py dossier
import sys; from export import *
ALL = [(i * 3 + t, fam(i), t) for i in range(64) for t in range(3)] + [(192 + i, getattr(fam5, f'L{i}'), 3) for i in range(20)] + [(212 + i * 3 + t, fam(64 + i), t) for i in range(16) for t in range(3)] + [(260 + i, getattr(fam7, f'L{20 + i}'), 3) for i in range(6)]
def dos(j, yaw=-38):
    n, f, t = j; s = S(); f(s, t); a, b, c, d = bounds(s, yaw); size = (150, 186, 220, 250)[t if t < 3 else 3]; sp = max(b - a, d - c) * 1.05; o = img(rig(s, size * 2, size * 2, 2, ((a + b) / 2, c + sp * .5 - sp * .02), sp, yaw, 16, line=2.5)); bx = o.getbbox(); bx = (bx[0] // 2 * 2, bx[1] // 2 * 2, (bx[2] + 1) // 2 * 2, (bx[3] + 1) // 2 * 2); o = o.crop(bx); o.save(f'{OUT}/b/{n}.webp', quality=90, method=6); return n, [o.width // 2, o.height // 2, round(size / 2 - bx[0] / 2)]
if __name__ == '__main__':
    os.makedirs(f'{OUT}/b', exist_ok=True); J = ALL if len(sys.argv) < 3 else [ALL[int(i)] for i in sys.argv[2].split(',')]
    with get_context('fork').Pool(4) as P: C = dict(P.imap_unordered(dos, J, 1)); json.dump(C, open(f'{OUT}/b.json', 'w')); print('DOS', len(C), flush=True)
