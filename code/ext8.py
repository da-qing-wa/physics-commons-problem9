"""'Derived' 4-block extension: from an m-rule R build a rule on m+4 coords of size |Y| + 6|M0| <= 8|M0|.
M0: measure on R x Z3 (label e).  Y is *derived* from M0:  Y(x,c) = 3 Psi_c(x),  Psi_c = sum_e M0(x,e)(1 - w^{2(e-c)}).
Linear conditions on M0 for a symmetry sigma = (pi, t) of E and shift delta:
  comp0(M0) = 1/9 (rule moments),  L0 comp2 = w^delta comp2 (L0 = sigma action),  (I+L1+L1^2) comp1 = 0 (L1 = w^delta L0).
Usage: ext8.py rules.json key tl [perm-mode: id|aut] [all-cand 0/1] [out.json outkey]"""
import sys, json, itertools, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack
from cub import OM, bins, weights, pts as allpts
from blockext2 import sym_op
from atoms import atoms
from cmilp import check

def solve(R, K, sym, cand, tl, M=2.0):
    pi, t, delta = sym; m = K.shape[1]; P = np.array(cand); xE, xe = P[:, :m], P[:, m]
    SE = (K @ xE.T) % 3
    A0 = OM ** SE; r0 = np.zeros(len(K), complex); r0[0] = 1 / 9
    A1 = OM ** ((SE + xe[None]) % 3); A2 = OM ** ((SE + 2 * xe[None]) % 3)
    L0 = sym_op(K, pi, t, 0); L1 = sym_op(K, pi, t, delta)
    C2 = (L0 - OM ** delta * np.eye(len(K))) @ A2; C1 = (np.eye(len(K)) + L1 + L1 @ L1) @ A1
    A = np.vstack([A0, C2, C1]); b = np.concatenate([r0, np.zeros(2 * len(K), complex)])
    c, *_ = np.linalg.lstsq(A, b, rcond=None)
    if np.linalg.norm(A @ c - b) > 1e-8: return None
    N = A.shape[1]; Rr = A.shape[0]
    Aeq = hstack([csr_matrix(np.block([[A.real, -A.imag], [A.imag, A.real]])), csr_matrix((2 * Rr, N))])
    I = identity(N, format="csr"); Z = csr_matrix((N, N))
    Ab = vstack([hstack([I, Z, -M * I]), hstack([-I, Z, -M * I]), hstack([Z, I, -M * I]), hstack([Z, -I, -M * I])])
    res = milp(np.r_[np.zeros(2 * N), np.ones(N)], constraints=[LinearConstraint(Aeq, np.r_[b.real, b.imag], np.r_[b.real, b.imag]), LinearConstraint(Ab, -np.inf, 0)],
               bounds=Bounds(np.r_[-M * np.ones(2 * N), np.zeros(N)], np.r_[M * np.ones(2 * N), np.ones(N)]),
               integrality=np.r_[np.zeros(2 * N), np.ones(N)], options={"time_limit": tl, "mip_rel_gap": 0})
    if res.x is None: return None
    sel = np.flatnonzero(res.x[2 * N:] > 0.5)
    c, *_ = np.linalg.lstsq(A[:, sel], b, rcond=None)
    if np.linalg.norm(A[:, sel] @ c - b) > 1e-8: return None
    return [(tuple(int(v) for v in P[i]), c[j]) for j, i in enumerate(sel)]

def derive_Y(M0, m):
    Y = {}
    for (x, wt) in M0:
        xE, e = x[:m], x[m]
        for c in range(3):
            Y[xE + (c,)] = Y.get(xE + (c,), 0) + 3 * wt * (1 - OM ** ((2 * e - 2 * c) % 3))
    return {p: v for p, v in Y.items() if abs(v) > 1e-12}

def assemble(Y, M0, sym, m):
    pi, t, delta = sym; At = atoms(); pts = {}
    def add(p, wt): pts[p] = pts.get(p, 0) + wt
    for y, cy in Y.items():
        for bp in At[('C', y[m])]: add(bp + y[:m], cy / 3)
    for k in range(3):
        for (x, wt) in M0:
            xE = list(x[:m]); e = x[m]
            for _ in range(k):
                xE = [(xE[pi[i]] + t[i]) % 3 for i in range(m)]; e = (e + delta) % 3
            for bp in At[('S', k, e)]: add(bp + tuple(xE), wt)
    pts = {p: v for p, v in pts.items() if abs(v) > 1e-12}
    return sorted(pts)

def rule_perms(R):
    S = set(R); m = len(R[0]); out = []
    for pi in itertools.permutations(range(m)):
        out.append(pi)
    return out

if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); R = [tuple(x) for x in d[sys.argv[2]]]; tl = float(sys.argv[3])
    mode = sys.argv[4] if len(sys.argv) > 4 else 'id'; allc = len(sys.argv) > 5 and sys.argv[5] == '1'
    m = len(R[0]); K = bins(m)
    cand = [tuple(int(v) for v in p) for p in allpts(m + 1)] if allc else [x + (e,) for x in R for e in range(3)]
    perms = [tuple(range(m))] if mode == 'id' else list(itertools.permutations(range(m)))
    best = None; t0 = time.time(); seen = 0
    for pi in perms:
        for t in itertools.product(range(3), repeat=m):
            for delta in (1, 2):
                M0 = solve(R, K, (pi, t, delta), cand, tl)
                if M0 is None: continue
                seen += 1
                Y = derive_Y(M0, m); T = assemble(Y, M0, (pi, t, delta), m); err, _ = check(T)
                if err < 1e-9 and (best is None or len(T) < len(best[0])):
                    best = (T, (pi, t, delta), len(M0), len(Y))
                    print(f"  sym={pi},{t},{delta}: |M0|={len(M0)} |Y|={len(Y)} -> n={m+4} size={len(T)} err={err:.0e}  ({time.time()-t0:.0f}s)", flush=True)
                    if len(sys.argv) > 7:
                        import os
                        out = json.load(open(sys.argv[6])) if os.path.exists(sys.argv[6]) else {}
                        out[sys.argv[7]] = [list(p) for p in T]; json.dump(out, open(sys.argv[6], "w"))
    print(f"{sys.argv[2]}: feasible symmetries {seen}; BEST {len(best[0]) if best else None} {best[1:] if best else ''} ({time.time()-t0:.0f}s)")
