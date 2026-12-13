"""Derived rules: eliminating coordinate p at value x (z_p = -omega^{-x}) kills slice x and reweights the others by
(1 - omega^{t-x}); projecting gives a rule on n-1 coords. Explore the derivation tree of a rule."""
import numpy as np, json, sys
from cub import OM, weights
def derived(T, c, p, x):
    rest = {}
    for t, ci in zip(T, c):
        if t[p] != x:
            k = t[:p] + t[p+1:]
            rest[k] = rest.get(k, 0) + ci * (1 - OM ** ((t[p] - x) % 3))
    rest = {k: v for k, v in rest.items() if abs(v) > 1e-10}
    return sorted(rest), np.array([rest[k] for k in sorted(rest)])
def slices(T):
    n = len(T[0]); return [tuple(sum(1 for t in T if t[p] == v) for v in range(3)) for p in range(n)]
if __name__ == "__main__":
    R = json.load(open('../results/rules.json')); T = [tuple(t) for t in R[sys.argv[1]]]
    c, _ = weights(T)
    print(len(T), 'slices', slices(T))
    seen = {}
    for p in range(len(T[0])):
        for x in range(3):
            D, d = derived(T, c, p, x)
            print(f' elim p={p} x={x}: size {len(D)}  slices {slices(D)}')
