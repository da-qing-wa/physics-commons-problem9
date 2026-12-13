"""Block extension with M0 restricted to candidates over the projections of two slices of Y (the 'derived rule'
construction), general affine symmetry, fast symmetry search.  Usage:
  blockext4.py Y.json key w ckill tl [maxsym] [out.json outkey]"""
import json, sys, time, itertools, os, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack
from cub import OM, bins, weights
from grade import slice_h
from blockext2 import sym_op, assemble
from cmilp import check

def fast_symmetries(h, K, maxn=200):
    m = K.shape[1]; idx = {tuple(k): i for i, k in enumerate(K)}
    supp = {tuple(k) for k, v in zip(K, h) if abs(v) > 1e-9}
    out = []
    for pi in itertools.permutations(range(m)):
        def img(S):
            T = [0] * m
            for j in range(m):
                if S[j]: T[pi[j]] = 1
            return tuple(T)
        if {img(S) for S in supp} != supp: continue
        L0 = None
        for t in itertools.product(range(3), repeat=m):
            # (L b)[S] = omega^{t.S} b[pi S]
            ok = None
            for S in supp:
                r = OM ** (np.dot(t, S) % 3) * h[idx[img(S)]] / h[idx[S]]
                d = int(round(np.angle(r) / (2 * np.pi / 3))) % 3
                if abs(r - OM ** d) > 1e-7 or (ok is not None and d != ok): ok = -1; break
                ok = d
            if ok is not None and ok >= 0:
                if ok == 0 and list(pi) == list(range(m)) and not any(t): continue
                out.append((pi, t, ok))
                if len(out) >= maxn: return out
    return out

def solve_M0(h, K, sym, cand, tl, M=2.0):
    pi, t, delta = sym; m = K.shape[1]; P = np.array(cand); xE, xe = P[:, :m], P[:, m]
    SE = (K @ xE.T) % 3
    A0 = OM ** SE; r0 = np.zeros(len(K), complex); r0[0] = 1 / 9
    A2 = OM ** ((SE + 2 * xe[None]) % 3); r2 = -h / 3
    A1 = OM ** ((SE + xe[None]) % 3); L1 = sym_op(K, pi, t, delta)
    C1 = (np.eye(len(K)) + L1 + L1 @ L1) @ A1
    A = np.vstack([A0, A2, C1]); b = np.concatenate([r0, r2, np.zeros(len(K), complex)])
    N = A.shape[1]; R = A.shape[0]
    c, *_ = np.linalg.lstsq(A, b, rcond=None)
    if np.linalg.norm(A @ c - b) > 1e-8: return None, "infeasible on candidates"
    Aeq = hstack([csr_matrix(np.block([[A.real, -A.imag], [A.imag, A.real]])), csr_matrix((2 * R, N))])
    I = identity(N, format="csr"); Z = csr_matrix((N, N))
    Ab = vstack([hstack([I, Z, -M * I]), hstack([-I, Z, -M * I]), hstack([Z, I, -M * I]), hstack([Z, -I, -M * I])])
    res = milp(np.r_[np.zeros(2 * N), np.ones(N)], constraints=[LinearConstraint(Aeq, np.r_[b.real, b.imag], np.r_[b.real, b.imag]), LinearConstraint(Ab, -np.inf, 0)],
               bounds=Bounds(np.r_[-M * np.ones(2 * N), np.zeros(N)], np.r_[M * np.ones(2 * N), np.ones(N)]),
               integrality=np.r_[np.zeros(2 * N), np.ones(N)], options={"time_limit": tl, "mip_rel_gap": 0})
    if res.x is None: return None, res.message
    sel = np.flatnonzero(res.x[2 * N:] > 0.5)
    c, *_ = np.linalg.lstsq(A[:, sel], b, rcond=None)
    if np.linalg.norm(A[:, sel] @ c - b) > 1e-8: return None, "lsq fail"
    return [(tuple(int(v) for v in P[i]), c[j]) for j, i in enumerate(sel)], f"status={res.status} bound={res.mip_dual_bound:.1f}"

if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); Y = [tuple(x) for x in (d[sys.argv[2]] if sys.argv[2] != '-' else d)]
    w = int(sys.argv[3]); ckill = sys.argv[4]; tl = float(sys.argv[5]); maxsym = int(sys.argv[6]) if len(sys.argv) > 6 else 50
    h, K = slice_h(Y, w); m = K.shape[1]
    proj = sorted({y[:w] + y[w+1:] for y in Y if ckill == 'none' or y[w] != int(ckill)})
    cand = [p + (e,) for p in proj for e in range(3)]
    t0 = time.time(); syms = fast_symmetries(h, K, maxsym)
    print(f"|Y|={len(Y)} w={w} kill={ckill}: |proj|={len(proj)} cand={len(cand)} symmetries={len(syms)} ({time.time()-t0:.0f}s)", flush=True)
    best = None
    for s in syms:
        M0, msg = solve_M0(h, K, s, cand, tl)
        if M0 is None: print("  ", s, msg, flush=True); continue
        T, c = assemble(Y, w, M0, s); err, _ = check(T)
        print(f"   {s} |M0|={len(M0)} {msg} -> n={len(T[0])} size={len(T)} err={err:.0e}", flush=True)
        if err < 1e-9 and (best is None or len(T) < len(best)):
            best = T
            if len(sys.argv) > 8:
                out = json.load(open(sys.argv[7])) if os.path.exists(sys.argv[7]) else {}
                out[sys.argv[8]] = [list(p) for p in T]; json.dump(out, open(sys.argv[7], "w"))
    print("BEST", len(best) if best else None)
