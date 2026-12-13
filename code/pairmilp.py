"""Lower-bound model for the V4 block family: two rules Y, X on m+1 coords (last coord = slice coord) with opposite
slice functions (comp2(X) = -comp2(Y)); minimise |Y| + 2|X|.  Usage: pairmilp.py m tl [kmax]"""
import sys, numpy as np, time
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack, block_diag
from cub import OM, bins, pts as allpts
m = int(sys.argv[1]); tl = float(sys.argv[2]); kmax = int(sys.argv[3]) if len(sys.argv) > 3 else None
P = allpts(m + 1); xE, xw = P[:, :m], P[:, m]; K1 = bins(m + 1); K = bins(m)
Arule = OM ** ((K1 @ P.T) % 3)                       # binary moments on m+1 coords
A2 = OM ** (((K @ xE.T) + 2 * xw[None]) % 3)         # comp2 moments on E
N = len(P); Z = np.zeros_like(Arule)
A = np.block([[Arule, np.zeros_like(Arule)], [np.zeros_like(Arule), Arule], [A2, A2]])
b = np.zeros(A.shape[0], complex); b[0] = 1; b[len(K1)] = 1
NN = 2 * N; R = A.shape[0]; M = 3.0
Aeq = hstack([csr_matrix(np.block([[A.real, -A.imag], [A.imag, A.real]])), csr_matrix((2 * R, NN))])
I = identity(NN, format="csr"); Zs = csr_matrix((NN, NN))
Ab = vstack([hstack([I, Zs, -M * I]), hstack([-I, Zs, -M * I]), hstack([Zs, I, -M * I]), hstack([Zs, -I, -M * I])])
cost = np.r_[np.ones(N), 2 * np.ones(N)]
cons = [LinearConstraint(Aeq, np.r_[b.real, b.imag], np.r_[b.real, b.imag]), LinearConstraint(Ab, -np.inf, 0)]
if kmax: cons.append(LinearConstraint(np.r_[np.zeros(2 * NN), cost][None], 0, kmax))
t0 = time.time()
res = milp(np.r_[np.zeros(2 * NN), cost], constraints=cons, bounds=Bounds(np.r_[-M * np.ones(2 * NN), np.zeros(NN)], np.r_[M * np.ones(2 * NN), np.ones(NN)]),
           integrality=np.r_[np.zeros(2 * NN), np.ones(NN)], options={"time_limit": tl, "mip_rel_gap": 0})
print(f"m={m}: status={res.status} obj={res.fun} bound={res.mip_dual_bound} t={time.time()-t0:.0f}s", flush=True)
if res.x is not None:
    y = res.x[2 * NN:] > 0.5
    Y = [tuple(int(v) for v in P[i]) for i in np.flatnonzero(y[:N])]; X = [tuple(int(v) for v in P[i]) for i in np.flatnonzero(y[N:])]
    print(f"  |Y|={len(Y)} |X|={len(X)}\n  Y={Y}\n  X={X}")
