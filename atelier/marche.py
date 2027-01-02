"""Marche des Échos à pattes, 8 images. Usage : marche.py dossier ids"""
import sys; A_ = sys.argv[1:]; import legendes as L; from legendes import *; import os; P0 = L.pose
def pose(f, k, NB): betes.MARCHE = k / NB * 2 * math.pi; return P0(f, k, NB)
L.pose = pose
def go(n): betes.MARCHE = None; return L.un((n, 8))
if __name__ == '__main__':
    os.makedirs(A_[0] + '/n', exist_ok=True)
    with get_context('fork').Pool(2) as P: R = P.map(go, [int(q) for q in A_[1].split(',')], 1)
    json.dump(dict(R), open(A_[0] + '/a.json', 'w'), separators=(',', ':')); print('ok', len(R))
