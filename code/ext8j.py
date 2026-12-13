"""Derived 4-block family, joint optimisation: M0 on X x Z3 (X = all of Z3^m), Y derived from M0 (linear),
minimise 6|M0| + |Y| (= size of the assembled rule on m+4 coords).  sigma = translation t (pi = id), shift delta.
t ranges over canonical types (1^a 2^b 0^rest) (the family is invariant under coordinate permutations).
Usage: ext8j.py m tl [a b delta] [out.json key]"""
import sys, json, itertools, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack, eye as speye
from cub import OM, bins, pts as allpts
from blockext2 import sym_op
from ext8 import derive_Y, assemble
from cmilp import check

def solve(m, t, delta, tl, M=2.0, MY=12.0):
    K = bins(m); pi = tuple(range(m))
    X = [tuple(int(v) for v in p) for p in allpts(m)]; cand = [x + (e,) for x in X for e in range(3)]
    P = np.array(cand); xE, xe = P[:, :m], P[:, m]; N = len(cand); nX = len(X)
    SE = (K @ xE.T) % 3
    A0 = OM ** SE; r0 = np.zeros(len(K), complex); r0[0] = 1 / 9
    A1 = OM ** ((SE + xe[None]) % 3); A2 = OM ** ((SE + 2 * xe[None]) % 3)
    L0 = sym_op(K, pi, t, 0); L1 = sym_op(K, pi, t, delta)
    A = np.vstack([A0, (L0 - OM ** delta * np.eye(len(K))) @ A2, (np.eye(len(K)) + L1 + L1 @ L1) @ A1])
    b = np.concatenate([r0, np.zeros(2 * len(K), complex)])
    if np.linalg.norm(A @ np.linalg.lstsq(A, b, rcond=None)[0] - b) > 1e-8: return None, "infeasible (linear)"
    # Y(x,c) = 3 sum_e M0(x,e)(1 - w^{2(e-c)}) : matrix D (3 nX x N), index x*3+c
    D = np.zeros((3 * nX, N), complex)
    for i, (x, e) in enumerate(zip(range(N), xe)):
        xi = i // 3
        for c in range(3): D[3 * xi + c, i] = 3 * (1 - OM ** ((2 * e - 2 * c) % 3))
    nY = 3 * nX
    # variables: Re M0 (N), Im M0 (N), yM (N), zY (nY)
    nv = 3 * N + nY
    Aeq = hstack([csr_matrix(np.block([[A.real, -A.imag], [A.imag, A.real]])), csr_matrix((2 * A.shape[0], N + nY))])
    I = identity(N, format="csr"); Z = csr_matrix((N, N)); ZY = csr_matrix((N, nY))
    Ab = vstack([hstack([I, Z, -M * I, ZY]), hstack([-I, Z, -M * I, ZY]), hstack([Z, I, -M * I, ZY]), hstack([Z, -I, -M * I, ZY])])
    Dr, Di = csr_matrix(D.real), csr_matrix(D.imag); IY = identity(nY, format="csr"); ZNY = csr_matrix((nY, N))
    # Re Y = Dr ReM - Di ImM ; Im Y = Di ReM + Dr ImM ; |.| <= MY zY
    AY = vstack([hstack([Dr, -Di, ZNY, -MY * IY]), hstack([-Dr, Di, ZNY, -MY * IY]),
                 hstack([Di, Dr, ZNY, -MY * IY]), hstack([-Di, -Dr, ZNY, -MY * IY])])
    obj = np.r_[np.zeros(2 * N), 6 * np.ones(N), np.ones(nY)]
    res = milp(obj, constraints=[LinearConstraint(Aeq, np.r_[b.real, b.imag], np.r_[b.real, b.imag]),
                                 LinearConstraint(Ab, -np.inf, 0), LinearConstraint(AY, -np.inf, 0)],
               bounds=Bounds(np.r_[-M * np.ones(2 * N), np.zeros(N + nY)], np.r_[M * np.ones(2 * N), np.ones(N + nY)]),
               integrality=np.r_[np.zeros(2 * N), np.ones(N + nY)], options={"time_limit": tl, "mip_rel_gap": 0})
    if res.x is None: return None, res.message
    sel = np.flatnonzero(res.x[2 * N:3 * N] > 0.5)
    c, *_ = np.linalg.lstsq(A[:, sel], b, rcond=None)
    # keep the MILP's own values (they also make Y sparse); fall back to lstsq
    v = res.x[:N] + 1j * res.x[N:2 * N]
    M0 = [(cand[i], v[i]) for i in sel]
    return M0, f"status={res.status} bound={getattr(res,'mip_dual_bound',None)}"

if __name__ == "__main__":
    m, tl = int(sys.argv[1]), float(sys.argv[2])
    if len(sys.argv) > 5: types = [(int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))]
    else: types = [(a, bb, dl) for a in range(m + 1) for bb in range(m + 1 - a) for dl in (1, 2) if a + bb > 0]
    best = None
    for a, bb, dl in types:
        t = tuple([1] * a + [2] * bb + [0] * (m - a - bb)); t0 = time.time()
        M0, msg = solve(m, t, dl, tl)
        if M0 is None: print(f"t={t} d={dl}: {msg}", flush=True); continue
        Y = derive_Y(M0, m); T = assemble(Y, M0, (tuple(range(m)), t, dl), m); err, _ = check(T)
        print(f"t={t} d={dl}: |M0|={len(M0)} |Y|={len(Y)} -> n={m+4} size={len(T)} err={err:.0e} {msg} ({time.time()-t0:.0f}s)", flush=True)
        if err < 1e-9 and (best is None or len(T) < len(best)):
            best = T
            if len(sys.argv) > 7:
                import os
                out = json.load(open(sys.argv[6])) if os.path.exists(sys.argv[6]) else {}
                out[sys.argv[7]] = [list(p) for p in T]; json.dump(out, open(sys.argv[6], "w"))
    print("BEST", len(best) if best else None)
