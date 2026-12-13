"""Block extension: rule Y on m+1 coords (slice coord w, slice function h) -> rule on m+4 coords
= 4-block (V4 atoms) x E, |rule| = |Y| + 6|M0|, where M0 is a measure on E x Z3 with
comp0 = 1/9, comp2 = -h/3, and comp1 killed on monomials S with t.S = -delta (mod 3); M_k = T^k M0 with
T: (x_E, e) -> (x_E + t, e + delta). Usage: blockext.py rules.json key w tl [gi] [kmax] [out.json outkey]"""
import json, sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack
from cub import OM, bins, pts as allpts, weights
from grade import slice_h, gradings
from atoms import atoms

def solve_M0(h, K, t, delta, tl, kmax=None, M=2.0, gens=None):
    m = K.shape[1]; P = allpts(m + 1); xE, xe = P[:, :m], P[:, m]
    SE = (K @ xE.T) % 3                                     # (2^m, 3^{m+1})
    rows, rhs = [], []
    A0 = OM ** SE; rows.append(A0); r = np.zeros(len(K), complex); r[0] = 1 / 9; rhs.append(r)
    A2 = OM ** ((SE + 2 * xe[None]) % 3); rows.append(A2); rhs.append(-h / 3)
    kill = ((K @ np.array(t)) % 3) == (-delta) % 3
    A1 = OM ** ((SE + xe[None]) % 3); rows.append(A1[kill]); rhs.append(np.zeros(kill.sum(), complex))
    A = np.vstack(rows); b = np.concatenate(rhs)
    N = A.shape[1]; R = A.shape[0]
    Aeq = hstack([csr_matrix(np.block([[A.real, -A.imag], [A.imag, A.real]])), csr_matrix((2 * R, N))])
    beq = np.r_[b.real, b.imag]
    I = identity(N, format="csr"); Z = csr_matrix((N, N))
    Ab = vstack([hstack([I, Z, -M * I]), hstack([-I, Z, -M * I]), hstack([Z, I, -M * I]), hstack([Z, -I, -M * I])])
    cons = [LinearConstraint(Aeq, beq, beq), LinearConstraint(Ab, -np.inf, 0)]
    if kmax: cons.append(LinearConstraint(np.r_[np.zeros(2 * N), np.ones(N)][None], 0, kmax))
    res = milp(np.r_[np.zeros(2 * N), np.ones(N)], constraints=cons,
               bounds=Bounds(np.r_[-M * np.ones(2 * N), np.zeros(N)], np.r_[M * np.ones(2 * N), np.ones(N)]),
               integrality=np.r_[np.zeros(2 * N), np.ones(N)], options={"time_limit": tl, "mip_rel_gap": 0})
    if res.x is None: return None, res
    sel = np.flatnonzero(res.x[2 * N:] > 0.5)
    # re-solve weights exactly on the support by least squares
    c, *_ = np.linalg.lstsq(A[:, sel], b, rcond=None)
    if np.linalg.norm(A[:, sel] @ c - b) > 1e-8: return None, res
    return [(tuple(int(v) for v in P[i]), c[j]) for j, i in enumerate(sel)], res

def assemble(Y, w, M0, t, delta):
    cY, _ = weights(Y); m = len(Y[0]) - 1; At = atoms(); pts = {}
    def add(p, wt): pts[p] = pts.get(p, 0) + wt
    for y, cy in zip(Y, cY):
        cc = y[w]; yE = y[:w] + y[w+1:]
        for bp in At[('C', cc)]: add(bp + yE, cy / 3)
    for k in range(3):
        for (x, wt) in M0:
            xE = tuple((x[i] + k * t[i]) % 3 for i in range(m)); e = (x[m] + k * delta) % 3
            for bp in At[('S', k, e)]: add(bp + xE, wt)
    pts = {p: v for p, v in pts.items() if abs(v) > 1e-12}
    return sorted(pts), np.array([pts[p] for p in sorted(pts)])

if __name__ == "__main__":
    R = json.load(open(sys.argv[1])); Y = [tuple(x) for x in R[sys.argv[2]]]; w = int(sys.argv[3]); tl = float(sys.argv[4])
    gi = int(sys.argv[5]) if len(sys.argv) > 5 else 0; kmax = int(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[6] != '-' else None
    h, K = slice_h(Y, w); gr, _ = gradings(h, K)
    if not gr: print("no grading"); sys.exit()
    t, delta = gr[gi]; t0 = time.time()
    M0, res = solve_M0(h, K, t, delta, tl, kmax)
    print(f"Y={sys.argv[2]}({len(Y)}) w={w} grading={t},{delta}: status={res.status} bound={getattr(res,'mip_dual_bound',None)} t={time.time()-t0:.0f}s")
    if M0 is None: print("no M0"); sys.exit()
    T, c = assemble(Y, w, M0, t, delta)
    from cmilp import check
    err, c2 = check(T)
    print(f"|M0|={len(M0)} -> rule n={len(T[0])} size={len(T)} (= {len(Y)} + 6*{len(M0)}) err={err:.1e}", flush=True)
    if err < 1e-9 and len(sys.argv) > 8:
        import os
        out = json.load(open(sys.argv[7])) if os.path.exists(sys.argv[7]) else {}
        out[sys.argv[8]] = [list(p) for p in T]; json.dump(out, open(sys.argv[7], "w"))
