"""Combinatorial necessary conditions (rigorous): for every set K of k coordinates and excluded values v (one per
coordinate in K), the points of S in the box prod_{p in K} (Z3 \ {v_p}) project onto the support of a rule on the
other n-k coordinates, so  #(S n box) >= #proj >= N(n-k).  Optional projection version for k=1..kp: union of
projections >= N(n-k) via OR variables.  0/1 ILP feasibility for |S| = s, origin in S (translation symmetry).
Usage: boxilp.py n s tl [kp]"""
import sys, itertools, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
NV = {0: 1, 1: 2, 2: 3, 3: 6, 4: 9, 5: 15, 6: 24}
n, s, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); kp = int(sys.argv[4]) if len(sys.argv) > 4 else 0
P = list(itertools.product(range(3), repeat=n)); N = len(P); ix = {p: i for i, p in enumerate(P)}
rows, lbs = [], []
aux = []   # (list of point indices) for OR variables
for k in range(1, n + 1):
    for K in itertools.combinations(range(n), k):
        for v in itertools.product(range(3), repeat=k):
            box = [i for i, p in enumerate(P) if all(p[K[j]] != v[j] for j in range(k))]
            if k <= kp and k < n:
                rest = [q for q in range(n) if q not in K]; groups = {}
                for i in box: groups.setdefault(tuple(P[i][q] for q in rest), []).append(i)
                ids = []
                for g in groups.values(): aux.append(g); ids.append(N + len(aux) - 1)
                rows.append(('aux', ids)); lbs.append(NV[n - k])
            else:
                rows.append(('pts', box)); lbs.append(NV[n - k])
nv = N + len(aux); A = lil_matrix((len(rows) + len(aux) + 1, nv))
for r, (kind, ids) in enumerate(rows):
    for i in ids: A[r, i] = 1
for a, g in enumerate(aux):          # u_a <= sum_{i in g} x_i
    r = len(rows) + a; A[r, N + a] = 1
    for i in g: A[r, i] = -1
A[len(rows) + len(aux), :N] = 1
lb = np.r_[lbs, -np.inf * np.ones(len(aux)), s]; ub = np.r_[np.inf * np.ones(len(rows)), np.zeros(len(aux)), s]
lo = np.zeros(nv); lo[ix[(0,) * n]] = 1
t = time.time()
res = milp(np.zeros(nv), constraints=[LinearConstraint(csr_matrix(A), lb, ub)], bounds=Bounds(lo, np.ones(nv)),
           integrality=np.ones(nv), options={"time_limit": tl})
print(f"n={n} |S|={s} kp={kp}: vars {nv}, constraints {len(rows)}+{len(aux)}: status={res.status} {res.message} ({time.time()-t:.0f}s)", flush=True)
