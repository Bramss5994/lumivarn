"""Points d'ancrage des effets (yeux, échine, bout de queue, gueule) dans le repère de chaque image."""
import sys; A_ = sys.argv[1:]; sys.argv[1:] = ['/tmp/vide']; from gba import *; import betes; from fiches import fiche
T = json.load(open('/tmp/gba2/t.json')); W = json.load(open(A_[0]))
def go(n):
    f, t = fiche(n); s = S(); betes.bete(s, f, t); yx = [p for p in s.p if p[3] == EYE]; h = np.mean([p[8:11] for p in yx], 0) * V(1, 1, 0) if yx else None; out = {}; src = W.get(str(n)) or T[str(n)]; mil = np.array([p[32:35] for p in s.p])
    if h is None: q = dict(ancres(s)); h = q['H']
    for c, yaw, pit in (('c', 36, 10), ('b', -38, 14)):
        r = src['r' + c]['t']; kx, ky = r[2] / .2, r[3] / .2; hp = proj(h, yaw, pit); P = lambda p: (lambda q: [round(r[0] + (q[0] - hp[0]) * kx, 3), round(r[1] - (q[1] - hp[1]) * ky, 3)])(proj(np.asarray(p, float), yaw, pit))
        g = V(math.sin(math.radians(yaw)) * math.cos(math.radians(pit)), math.sin(math.radians(pit)), math.cos(math.radians(yaw)) * math.cos(math.radians(pit))); y = [P(np.array(p[8:11]) + np.array(p[17:20]) * p[14] * .6) for p in yx if np.dot(p[17:20], g) > .25]
        ec = getattr(s, 'echine', None) or [V(float(np.median(mil[:, 0])), float(mil[:, 1].max()), 0)]; out[c] = dict(y=y, e=[P(q) for q in ec], q=P(getattr(s, 'bout', mil[mil[:, 0].argmin()])), g=P(getattr(s, 'gueule', h)))
    return str(n), out
if __name__ == '__main__':
    with get_context('fork').Pool(2) as P: R = P.map(go, [n for n in range(348) if str(n) in W or len(A_) < 3 and str(n) in T], 4)
    json.dump(dict(R), open(A_[1], 'w'), separators=(',', ':')); print('ok')
