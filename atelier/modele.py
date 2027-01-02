"""Modèles 3D des Échos : proportions adultes, palette retravaillée, maillage lissé, articulations. Usage : python3 modele.py dossier [ids]"""
import sys; AR = sys.argv[:]; sys.argv[1:] = ['/tmp/vide']
import export2, export3, ctypes, os, json, zlib, base64, struct; from kit import *; from evo import ancres, EYE, echelle; from multiprocessing import get_context
_m = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'maille.so')); _f = np.ctypeslib.ndpointer(np.float32, flags='C'); _i = np.ctypeslib.ndpointer(np.int32, flags='C'); _m.mailler.argtypes = [_f, ctypes.c_int, ctypes.c_int, _f, ctypes.c_int, _i, ctypes.c_int, ctypes.POINTER(ctypes.c_int)]
import subprocess
CORPS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'corps.json')))
ORDRE = ('ail', 'mem', 'boi', 'cri', 'cor', 'nag', 'arm', 'epi', 'que')
import recettes; _rec = recettes.recette
def sobre(i, t):
    """Une seule idée forte par stade : pas d'auréole, d'orbes ni de couronne."""
    r, els = _rec(i, t)
    if '|' in r: a, b = r.split('|'); o = sorted([x for x in b.split() if x[:3] in ORDRE], key=lambda x: ORDRE.index(x[:3]))[:(0, 1, 2)[t]]; r = a + '|' + ' '.join(o)
    return r, els
for m in (recettes, export2, export3):
    if hasattr(m, 'recette'): m.recette = sobre
def adulte(s, t, corps):
    """Tête plus petite, yeux plus étroits sous une arcade, museau gardé : fini l'air de peluche."""
    a = ancres(s); H, hr = a['H'], a['hr']; neck = H - V(.35, .8, 0) * hr; f = (.9, .82, .76, .84)[t]; fy = (.82, .74, .68, .76)[t]; out = []
    haut = corps in ('quad', 'stag') and a['C'][1] > .2; mv = V(.1, .42, 0) * hr * (.5, .9, 1.15, .6)[t] if haut else V(0, 0, 0)
    if haut: q = max((p for p in s.p if p[0] == 1 and p[3] != EYE), key=lambda p: p[14] * p[15] * p[16]); mat = M(tuple(q[26:29]), tuple(q[29:32]), 0)
    for p in s.p:
        p = np.array(p, float); m = p[32:35]; d = np.linalg.norm((m - H) * V(1, 1, .8)); av = m[0] > H[0] + hr * .5; w = 1 - min(1, max(0, (d - hr * (2.5 if av else 1.3)) / (hr * (.6 if av else .9))))
        if p[35] > hr * 2.6: w = 0
        if w > 0:
            echelle(p, neck, 1 + (f - 1) * w); p[8:11] += mv * w; p[32:35] += mv * w
            if p[0] in (0, 7): p[11:14] += mv * w
            if p[0] == 7: p[14:17] += mv * w
        if p[3] == EYE: r0 = p[14]; p[14:17] *= fy; p[35] *= fy; g = p[17:20]; p[8:11] += g * (r0 - p[14] + p[14] * .3); p[32:35] = p[8:11]
        if p[0] == 2: p[16] = max(p[16], .02); p[35] += .01
        if p[0] == 7: p[36] = max(p[36], .016); p[35] += .01
        if p[0] in (0, 4): p[15 if p[0] == 4 else 14] = max(p[15 if p[0] == 4 else 14], .017); p[15] = max(p[15], .012)
        out.append(list(p))
    s.p = out
    if haut: H2 = neck + (H - neck) * f + mv; C, br = a['C'], a['br']; s.group(); s.ell(C + V(.52, .02, 0) * br, V(.5, .78, .72) * br, mat, .07).cone(C + V(.62, .3, 0) * br, H2 - V(.3, .25, 0) * hr * f, min(br[1], br[2]) * .58, hr * f * .56, mat, .08)
    b = ancres(s); hm = min((p for p in s.p if p[0] == 1 and p[3] != EYE), key=lambda p: np.linalg.norm(np.array(p[8:11]) * V(1, 1, 0) - b['H']), default=None)
    if hm is not None and t: # arcades sourcilières : le regard devient décidé
        for p in [q for q in s.p if q[3] == EYE]:
            c, r, g = np.array(p[8:11]), p[14], np.array(p[17:20]); z = np.sign(c[2]) or 1; up = V(0, 1, 0); sd = nrm(np.cross(g, up)) * z; n = nrm(up * .95 - sd * .3 + g * .3); s.group(); s.ell(c + n * r * 1.16 - g * r * .1, (r * 1.0, r * .3, r * 1.25), M(tuple(np.array(hm[26:29]) * .82), tuple(np.array(hm[29:32]) * .82)), .02, d=np.cross(n, np.cross(g, n)), up=n)
    return b
def palette(c, N, P, a):
    """Deux ou trois teintes naturelles : saturation tenue, teintes isolées assourdies, dos plus sombre, ventre plus clair."""
    mx, mn = c.max(1), c.min(1); L = (c @ [.3, .59, .11])[:, None]; S = (mx - mn) / np.maximum(mx, 1e-4); d = np.maximum(mx - mn, 1e-5); r, g, b = c.T; h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60; w = (S > .22) * S
    his = np.bincount((h / 15).astype(int) % 24, w, 24); his = his + np.roll(his, 1) + np.roll(his, -1); h1 = his.argmax() * 15 + 7; dd = lambda u, v: np.abs((u - v + 180) % 360 - 180); cen = np.arange(24) * 15 + 7; h2 = np.where(dd(cen, h1) > 45, his, 0).argmax() * 15 + 7; loin = np.clip((np.minimum(dd(h, h1), dd(h, h2)) - 30) / 40, 0, 1)
    froid = np.exp(-((dd(h, 275)) / 50) ** 2); cible = np.where(S > .38, .38 + (S - .38) * .5, S) * (1 - .55 * loin) * (1 - .4 * froid); c = L + (c - L) * (cible / np.maximum(S, 1e-4))[:, None]; c = np.clip(c, 0, 1) ** 1.08
    up = np.clip(N[:, 1] * .5 + .5, 0, 1); c = c * (1.08 - .2 * up)[:, None]; c += (np.array([1, .95, .86]) * .06 * (1 - up)[:, None]); return np.clip(c, 0, 1)
def maille(s, N=76):
    a = np.array([p for p in s.p if p[3] != EYE], np.float32); MV, MT = 160000, 320000; o = np.zeros((MV, 12), np.float32); ix = np.zeros((MT, 3), np.int32); nt = ctypes.c_int(); nv = _m.mailler(a, len(a), N, o, MV, ix, MT, ctypes.byref(nt)); assert nv > 0, nv; return o[:nv].copy(), ix[:nt.value].copy()
def emballe(o, ix, yeux, a, corps):
    P = o[:, :3]; lo, hi = P.min(0), P.max(0); e = float((hi - lo).max()); q = np.round((P - lo) / e * 65535).astype(np.uint16); n = np.round(o[:, 3:6] * 127).astype(np.int8); c = np.round(np.clip(np.concatenate([o[:, 6:9], o[:, 9:10]], 1), 0, 1) * 255).astype(np.uint8); m = np.round(np.clip(o[:, 10:12], 0, 1) * 255).astype(np.uint8); d = np.diff(ix.ravel(), prepend=0).astype(np.int32); q2 = np.diff(q.astype(np.int32), axis=0, prepend=0).astype(np.int16)
    z = zlib.compressobj(9, zlib.DEFLATED, -15); raw = np.concatenate([q2.T.ravel().view(np.uint8), n.T.ravel().view(np.uint8), c.T.ravel(), m.T.ravel(), d.view(np.uint8).reshape(-1, 4).T.ravel()]); b = z.compress(raw.tobytes()) + z.flush()
    if yeux: y = np.array(yeux[0][:3]); r = yeux[0][3]; hp = np.abs(np.linalg.norm(P - y - V(0, .5, 0) * r, axis=1) - r * 1.7); pe = np.median(o[np.argsort(hp)[:50], 6:9], 0)
    else: pe = V(.4, .35, .3)
    return dict(peau='#%02x%02x%02x' % tuple(int(x * 240) for x in pe), v=len(o), t=len(ix), lo=[round(float(x), 4) for x in lo], e=round(e, 5), yeux=yeux, H=[round(float(x), 3) for x in a['H']], hr=round(a['hr'], 3), C=[round(float(x), 3) for x in a['C']], br=[round(float(x), 3) for x in a['br']], corps=corps, d=base64.b64encode(b).decode())
def trie(o, ix):
    """Retire les miettes détachées du corps (bulles, étincelles) : le jeu ajoute ses propres particules."""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    e = np.concatenate([ix[:, :2], ix[:, 1:]]); _, l = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(o),) * 2), directed=False); ok = np.zeros(l.max() + 1, bool)
    for k in range(l.max() + 1): P = o[l == k, :3]; ok[k] = (P.max(0) - P.min(0)).max() > .13 or len(P) > len(o) * .04
    return o, ix[ok[l[ix[:, 0]]]]
def simplifie(o, ix, cible):
    V0 = o[:, :3].copy(); pas = float(np.linalg.norm(V0[ix[:400, 0]] - V0[ix[:400, 1]], axis=1).mean())
    """Allège en gardant formes et motifs de couleur (meshoptimizer)."""
    r = subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'allege.mjs'), str(len(o)), str(len(ix)), str(cible)], input=o.tobytes() + ix.astype(np.uint32).tobytes(), stdout=subprocess.PIPE, check=True).stdout; nv, nt = struct.unpack('<II', r[:8]); o, ix = np.frombuffer(r, np.float32, nv * 12, 8).reshape(-1, 12).copy(), np.frombuffer(r, np.int32, nt * 3, 8 + nv * 48).reshape(-1, 3).copy()
    from scipy.spatial import cKDTree
    P = o[:, :3][ix]; l = np.linalg.norm(P - np.roll(P, 1, 1), axis=2).max(1); T_ = cKDTree(V0[::2]); g = l > .1; ok = np.ones(len(ix), bool); c = np.concatenate([P[g].mean(1), (P[g][:, 0] + P[g][:, 1]) / 2, (P[g][:, 1] + P[g][:, 2]) / 2, (P[g][:, 0] + P[g][:, 2]) / 2]); d = T_.query(c)[0].reshape(4, -1).max(0) if g.any() else []; ok[g] = d < pas * 3.2
    return o, ix[ok]
def go(j):
    n, i, t = j
    if os.path.exists(f'{AR[1]}/{n}.json') and len(AR) < 3: return n, 0
    s, t = export3.faire(n, i, t); corps = CORPS[n]; a = adulte(s, t, corps); o, ix = maille(s, 150)
    o, ix = trie(o, ix)
    o, ix = simplifie(o, ix, (5200, 7000, 8600, 11000)[t])
    pied = corps in ('quad', 'stag', 'golem', 'bird', 'drake'); yc = a['C'][1]; k = (1.14, 1.2, 1.26, 1.14)[t] if pied and yc > .2 else 1
    def etire(P): P = P.copy(); d = np.clip(P[:, 1], 0, yc) * (k - 1); P[:, 1] += d; return P
    yeux = [[*(round(float(x), 4) for x in etire(np.array([p[8:11]], float))[0]), round(p[14], 4), round(p[15] / p[14], 3), *(round(float(x), 3) for x in p[17:20]), '#%02x%02x%02x' % tuple(int(max(0, min(1, x)) * 255) for x in p[26:29]), '#%02x%02x%02x' % tuple(int(max(0, min(1, x)) * 255) for x in p[29:32]), round(p[36], 2), round(p[38], 2)] for p in s.p if p[3] == EYE]
    o[:, 6:9] = palette(o[:, 6:9], o[:, 3:6], o[:, :3], a); P = etire(o[:, :3]); o[:, :3] = P; g = o[:, 3:6]; g[:, 1] /= np.where(P[:, 1] < yc * k, k, 1); g /= np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-6)
    for q in ('H', 'C'): a[q] = etire(np.array([a[q]], float))[0]
    json.dump(emballe(o, ix, yeux, a, corps), open(f'{AR[1]}/{n}.json', 'w'), separators=(',', ':')); return n, len(o)
if __name__ == '__main__':
    os.makedirs(AR[1], exist_ok=True); J = export2.J + [(192 + i, None, 3) for i in range(20)] + [(260 + i, None, 3) for i in range(6)]
    if len(AR) > 2: J = [j for j in J if str(j[0]) in AR[2].split(',')]
    with get_context('fork').Pool(2) as P:
        for k, (n, v) in enumerate(P.imap_unordered(go, J, 1)): (k % 20 == 0 or len(AR) > 2) and print(k, n, v, flush=True)
    print('ok', len(J))
