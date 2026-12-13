"""Is there a 14-point cubature rule on Z_3^5?  Full MILP over all 243 points with: origin in the support (WLOG by
translation), every coordinate slice of size <= 5 (valid for |T|=14 by the slice inequality |T|-s_x >= N(4)=9),
|T| <= kmax.  Coefficients boxed |Re c|,|Im c| <= M (units 3^{-n/2}).  Usage: n5.py kmax tl M"""
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack
from cmilp import mats
from cub import pts as allpts
kmax, tl, M = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
P = [tuple(int(v) for v in p) for p in allpts(5)]; n = 5
A = mats(P)                       # variables c' = 3^{n/2} c (normalised units)
N = len(P); R = A.shape[0]
Aeq = hstack([csr_matrix(np.block([[A.real, -A.imag], [A.imag, A.real]])), csr_matrix((2 * R, N))])
beq = np.zeros(2 * R)
# moment at k=0 must be 1 in original units -> sum c = 1 -> in scaled units sum c' = 3^{n/2}
beq[0] = 3 ** (n / 2); A = None
I = identity(N, format="csr"); Z = csr_matrix((N, N))
Ab = vstack([hstack([I, Z, -M * I]), hstack([-I, Z, -M * I]), hstack([Z, I, -M * I]), hstack([Z, -I, -M * I])])
cons = [LinearConstraint(Aeq, beq, beq), LinearConstraint(Ab, -np.inf, 0),
        LinearConstraint(np.r_[np.zeros(2 * N), np.ones(N)][None], 0, kmax)]
S = []
for p in range(n):
    for x in range(3):
        row = np.zeros(3 * N); row[2 * N + np.array([i for i, q in enumerate(P) if q[p] == x])] = 1; S.append(row)
cons.append(LinearConstraint(np.array(S), 0, kmax - 9))
lb = np.r_[-M * np.ones(2 * N), np.zeros(N)]; ub = np.r_[M * np.ones(2 * N), np.ones(N)]
lb[2 * N + P.index((0,) * n)] = 1
t = time.time()
res = milp(np.r_[np.zeros(2 * N), np.ones(N)], constraints=cons, bounds=Bounds(lb, ub),
           integrality=np.r_[np.zeros(2 * N), np.ones(N)], options={"time_limit": tl, "mip_rel_gap": 0})
print(f"kmax={kmax} M={M}: status={res.status} {res.message} bound={getattr(res,'mip_dual_bound',None)} t={time.time()-t:.0f}s", flush=True)
if res.x is not None:
    sel = np.flatnonzero(res.x[2 * N:] > 0.5); print(len(sel), [P[i] for i in sel])
