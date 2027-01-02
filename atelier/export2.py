import sys; AR = sys.argv[:]; sys.argv[1:] = ['/tmp/vide']
import export, json, os, fam5, fam7, nouveaux; from kit import *; from evo import evoluer; from recettes import recette; from multiprocessing import get_context
OUT = AR[1]; os.makedirs(OUT, exist_ok=True); export.OUT = OUT; os.makedirs(OUT + '/c', exist_ok=True)
def go(j):
    n, i, t = j
    if i is None: return export.crea((n, getattr(*{True: (fam5, f'L{n - 192}'), False: (fam7, f'L{n - 240}')}[n < 212]), 3))
    base = getattr(nouveaux, f'f{i}') if i >= 80 else export.fam(i)
    def f(s, t):
        base(s, t); r, els = recette(i, t)
        if i < 80: evoluer(s, t, r, els)
    return export.crea((n, f, t))
J = [(i * 3 + t, i, t) for i in range(64) for t in range(3)] + [(212 + i * 3 + t, 64 + i, t) for i in range(16) for t in range(3)] + [(266 + i * 3 + t, 80 + i, t) for i in range(16) for t in range(3)]
if __name__ == '__main__':
    with get_context('fork').Pool(2) as P: json.dump(dict(P.map(go, J, 1)), open(OUT + '/c.json', 'w')); print('ok', len(J))
