import sys, importlib, multiprocessing as mp
from kit import *
def bounds(s, yaw=50):
    o = rig(s, 60, 60, 1, (0, .8), 3.4, yaw, line=.5)[..., 3] > .1; y, x = np.where(o); q = 3.4 / 60; return (x.min() - 30) * q, (x.max() + 1 - 30) * q, .8 + (30 - y.max() - 1) * q, .8 + (30 - y.min()) * q
def fit(s, sz, lim, SS=2):
    a, b, c, d = bounds(s); sp = max(lim, (b - a) * 1.08, (d - c) * 1.08); return img(rig(s, sz, sz, SS, ((a + b) / 2, c + sp * .49 - sp * .02), sp, line=1.4))
def one(a):
    f, t, sz = a; s = S(); f(s, t); return fit(s, sz, [1.25, 1.55, 1.95][t] if f.__name__[0] == 'f' else 2.1)
if __name__ == '__main__':
    m = importlib.import_module(sys.argv[1]); fs = [getattr(m, n) for n in sorted((n for n in dir(m) if n[0] in 'fL' and n[1:].isdigit()), key=lambda n: int(n[1:]))]
    if len(sys.argv) > 3: fs = [getattr(m, n) for n in sys.argv[3].split(',')]
    with mp.Pool(2) as P: ims = P.map(one, [(f, t, 190) for f in fs for t in ((0, 1, 2) if f.__name__[0] == 'f' else (0,))], 1)
    sheet(ims, 6).save(sys.argv[2])
