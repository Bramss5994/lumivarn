"""Le dragon d'or de l'écran titre : 16 images de souffle, puis 8 images où il déploie ses ailes."""
import sys; D = sys.argv[1]; sys.argv[1:] = ['/tmp/vide']; from gba import *; import betes; from fiches import fiche
f, t = fiche(314); f = {**f, 'plan': 'her'}; P_ = [(math.sin(k / 16 * 6.2832), 0) for k in range(16)] + [(0, (1 - math.cos((k + 1) / 8 * math.pi)) / 2) for k in range(8)]; yaw, pit, dim = 30, 8, 124
def mk(j): s = S(); betes.bete(s, {**f, 'br': P_[j][0], 'ou': P_[j][1]}, t); return s
def rendu(a): j, G, c, sp = a; return np.array(img(rig(mk(j), G, G, 1, c, sp, yaw, pit, line=2.6)))
if __name__ == '__main__':
    B = np.array([bounds(mk(j), yaw) for j in range(0, 24, 2)] + [bounds(mk(23), yaw)]); x0, x1, y0, y1 = B[:, 0].min(), B[:, 1].max(), B[:, 2].min() - .05, B[:, 3].max() + .05; E = max(x1 - x0, y1 - y0) * 1.04; F = -(-dim // 4) * 4 + 8; sp = E; G = F * 5
    with get_context('fork').Pool(2) as P: I = P.map(rendu, [(j, G, ((x0 + x1) / 2, (y0 + y1) / 2), sp) for j in range(24)], 1)
    st = np.concatenate(I, 1); st[0, 0] = st[-1, -1] = [0, 0, 0, 1]; o, (dx, dy, W, H, bx) = gros(Image.fromarray(st), F * 24, [], 3); fr = [o.crop((dx + k * F - 1, dy - 1, dx + k * F + F - 1, dy + F - 1)) for k in range(24)]; b = [q.getbbox() for q in fr]; b = (min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b)); w, h = b[2] - b[0], b[3] - b[1]; r = Image.new('RGBA', (w * 24, h)); [r.paste(q.crop(b), (k * w, 0)) for k, q in enumerate(fr)]; r.save(D + '/roi.webp', lossless=True, method=6); print(w, h)
