"""Dissect a rule along a coordinate p: slices, and derived rules after eliminating coordinate p at value x."""
import numpy as np, sys, ast, json
from cubature import moment_matrix
OM = np.exp(2j*np.pi/3)
T = [tuple(t) for t in ast.literal_eval(open(sys.argv[1]).read())]
p = int(sys.argv[2]); n = len(T[0])
pts, A = moment_matrix(n); idx = {tuple(q): i for i, q in enumerate(pts)}
e = np.zeros(A.shape[0]); e[0] = 1
c, *_ = np.linalg.lstsq(A[:, [idx[t] for t in T]], e, rcond=None)
def proj(t): return t[:p] + t[p+1:]
for x in range(3):
    sl = [(t, ci) for t, ci in zip(T, c) if t[p] == x]
    print(f"slice x_{p}={x}: {len(sl)} points:", [proj(t) for t, _ in sl])
    # derived rule: z_p = -omega^{-x}: factor (1 - omega^{t_p - x})
    rest = {}
    for t, ci in zip(T, c):
        if t[p] != x:
            rest[proj(t)] = rest.get(proj(t), 0) + ci * (1 - OM ** ((t[p] - x) % 3))
    rest = {k: v for k, v in rest.items() if abs(v) > 1e-12}
    pts2, A2 = moment_matrix(n - 1); idx2 = {tuple(q): i for i, q in enumerate(pts2)}
    v = np.zeros(len(pts2), complex)
    for k, val in rest.items(): v[idx2[k]] = val
    e2 = np.zeros(A2.shape[0]); e2[0] = 1
    print(f"   derived rule without x_{p}={x}: {len(rest)} points, valid: {np.allclose(A2 @ v, e2)}")
    json.dump(sorted(rest), open(f"../runs/derived_p{p}_x{x}.json", "w"))
