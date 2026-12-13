"""Enumerate all minimum realisations (support size k) of a target poly on Z_3^m by MILP with no-good cuts.
Usage: enum_real.py rules.json key w k tl maxsol out.json"""
import sys, json, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack
from grade import slice_h
from cub import OM, bins, pts as allpts
R = json.load(open(sys.argv[1])); Y = [tuple(x) for x in R[sys.argv[2]]]; w = int(sys.argv[3]); k = int(sys.argv[4])
tl = float(sys.argv[5]); maxsol = int(sys.argv[6])
h, K = slice_h(Y, w); m = K.shape[1]; tg = h / h[np.argmax(np.abs(h))]
P = allpts(m); A = OM ** ((K @ P.T) % 3); N = len(P); Rr = len(K); M = 4.0
Aeq = hstack([csr_matrix(np.block([[A.real, -A.imag], [A.imag, A.real]])), csr_matrix((2 * Rr, N))])
I = identity(N, format="csr"); Z = csr_matrix((N, N))
Ab = vstack([hstack([I, Z, -M * I]), hstack([-I, Z, -M * I]), hstack([Z, I, -M * I]), hstack([Z, -I, -M * I])])
cons = [LinearConstraint(Aeq, np.r_[tg.real, tg.imag], np.r_[tg.real, tg.imag]), LinearConstraint(Ab, -np.inf, 0),
        LinearConstraint(np.r_[np.zeros(2 * N), np.ones(N)][None], k, k)]
sols = []; t0 = time.time()
while len(sols) < maxsol and time.time() - t0 < tl:
    res = milp(np.zeros(3 * N), constraints=cons, bounds=Bounds(np.r_[-M * np.ones(2 * N), np.zeros(N)], np.r_[M * np.ones(2 * N), np.ones(N)]),
               integrality=np.r_[np.zeros(2 * N), np.ones(N)], options={"time_limit": max(10, tl - (time.time() - t0))})
    if res.x is None: print("no more:", res.message); break
    sel = np.flatnonzero(res.x[2 * N:] > 0.5)
    c, *_ = np.linalg.lstsq(A[:, sel], tg, rcond=None)
    sols.append(([tuple(int(v) for v in P[i]) for i in sel], [[float(z.real), float(z.imag)] for z in c]))
    cut = np.zeros(3 * N); cut[2 * N + sel] = 1
    cons.append(LinearConstraint(cut[None], 0, k - 1))
    print(len(sols), sols[-1][0], f"{time.time()-t0:.0f}s", flush=True)
json.dump({"h": [[float(z.real), float(z.imag)] for z in tg], "sols": sols}, open(sys.argv[7], "w"))
