"""Express a rule with a V4-atom 4-block (coords 0-3) as atom measures on E (remaining coords); print psi, a_k, b_k
(normalised: psi = 9 phi, a_k = 9 F_k^0, b_k = 9 F_k^1) as binary-moment polys on E."""
import json, sys, numpy as np
from cub import OM, bins, weights
from atoms import atoms
A = atoms(); lookup = {}
for name, pts in A.items():
    for p in pts: lookup[p] = name
T = [tuple(t) for t in json.load(open(sys.argv[1]))[sys.argv[2]]] if len(sys.argv) > 2 else [tuple(t) for t in json.load(open(sys.argv[1]))]
c, err = weights(T); n = len(T[0]); m = n - 4; K = bins(m)
meas = {}
for t, w in zip(T, c):
    nm = lookup[t[:4]]; meas.setdefault(nm, {}); meas[nm][t[4:]] = meas[nm].get(t[4:], 0) + w
# consistency: pair atoms must give equal weights on both points -> check via counting
def poly(mu):
    if not mu: return np.zeros(len(K), complex)
    P = np.array(list(mu)); w = np.array(list(mu.values()))
    return (OM ** ((K @ P.T) % 3)) @ w
# pair atom measure: weights per point; atom measure = weight of one point (both equal if V4-invariant)
def atom_poly(nm):
    mu = meas.get(nm, {})
    return poly(mu) / (2 if nm[0] == 'S' else 1)
Phi = {(k, e): atom_poly(('S', k, e)) for k in range(3) for e in range(3)}
Psi = {cc: atom_poly(('C', cc)) for cc in range(3)}
F = {(k, j): sum(OM ** (j * e) * Phi[(k, e)] for e in range(3)) for k in range(3) for j in range(3)}
G = {j: sum(OM ** (j * cc) * Psi[cc] for cc in range(3)) for j in range(3)}
def fmt(v):
    return {''.join(map(str, k)): f"{abs(x):.4f}@{np.angle(x)*6/np.pi:+.1f}" for k, x in zip(K, v) if abs(x) > 1e-9}
print('G0', fmt(G[0]), 'G1', fmt(G[1]))
print('psi = 9 phi:', fmt(9 * F[(0, 2)]), ' (F_k^2 equal:', np.allclose(F[(0,2)], F[(1,2)]) and np.allclose(F[(0,2)], F[(2,2)]), ')')
for k in range(3):
    print(f'k={k}: a_k', fmt(9 * F[(k, 0)]), ' b_k', fmt(9 * F[(k, 1)]))
    print('      supports per e:', [len([1 for p in meas.get(('S', k, e), {})]) for e in range(3)])
print('Psi supports:', [len(meas.get(('C', cc), {})) for cc in range(3)])
