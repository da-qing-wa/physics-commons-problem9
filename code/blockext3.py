"""[blockext3: relaxed comp0 condition sum_k comp0(T^k M0) = 1/3]
Block extension with a general affine symmetry sigma(x)_i = x_{pi(i)} + t_i of E and e-shift delta:
need phi o sigma = omega^delta phi (phi = -h/3). M_k = T^k M0, T(x_E, e) = (sigma(x_E), e + delta);
hidden condition (I + L + L^2) comp1(M0) = 0 with (L b)[S] = omega^delta omega^{t.S} b[pi S].
Usage: blockext2.py rules.json key w tl [si] [kmax] [out.json outkey]   (si = index of symmetry to use)"""
import json, sys, time, itertools, os, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix, identity, hstack, vstack
from cub import OM, bins, pts as allpts, weights
from grade import slice_h
from atoms import atoms

def sym_op(K, pi, t, delta):
    """matrix L on moment vectors: (L b)[S] = omega^delta omega^{t.S} b[pi(S)], pi(S) = {pi(i): i in S}"""
    idx = {tuple(k): i for i, k in enumerate(K)}; n = len(K); L = np.zeros((n, n), complex)
    for i, S in enumerate(K):
        piS = [0] * K.shape[1]
        for j in range(K.shape[1]):
            if S[j]: piS[pi[j]] = 1
        L[i, idx[tuple(piS)]] = OM ** ((delta + np.dot(t, S)) % 3)
    return L

def symmetries(h, K):
    m = K.shape[1]; out = []
    for pi in itertools.permutations(range(m)):
        for t in itertools.product(range(3), repeat=m):
            for delta in range(3):
                # phi o sigma = omega^delta phi  <=>  L0 h = omega^{delta} h with L0 = sym_op(.., delta=0) ... use 2*delta convention below
                L = sym_op(K, pi, t, 0)
                if np.allclose(L @ h, OM ** delta * h):
                    out.append((pi, t, delta))
    return out

def solve_M0(h, K, sym, tl, kmax=None, M=2.0):
    pi, t, delta = sym; m = K.shape[1]; P = allpts(m + 1); xE, xe = P[:, :m], P[:, m]
    SE = (K @ xE.T) % 3
    A0 = OM ** SE; r0 = np.zeros(len(K), complex); r0[0] = 1 / 3
    L0 = sym_op(K, pi, t, 0)
    A0 = (np.eye(len(K)) + L0 + L0 @ L0) @ A0          # relaxed: sum_k comp0(M_k) = 1/3
    A2 = OM ** ((SE + 2 * xe[None]) % 3); r2 = -h / 3
    A1 = OM ** ((SE + xe[None]) % 3)
    # comp_j(T P) = omega^{j delta} comp_j(P) o sigma ; L1 b = omega^delta (b o sigma)
    L1 = sym_op(K, pi, t, delta)
    C1 = (np.eye(len(K)) + L1 + L1 @ L1) @ A1
    A = np.vstack([A0, A2, C1]); b = np.concatenate([r0, r2, np.zeros(len(K), complex)])
    # drop dependent rows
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
    c, *_ = np.linalg.lstsq(A[:, sel], b, rcond=None)
    if np.linalg.norm(A[:, sel] @ c - b) > 1e-8: return None, res
    return [(tuple(int(v) for v in P[i]), c[j]) for j, i in enumerate(sel)], res

def assemble(Y, w, M0, sym):
    pi, t, delta = sym
    cY, _ = weights(Y); m = len(Y[0]) - 1; At = atoms(); pts = {}
    def add(p, wt): pts[p] = pts.get(p, 0) + wt
    for y, cy in zip(Y, cY):
        yE = y[:w] + y[w+1:]
        for bp in At[('C', y[w])]: add(bp + yE, cy / 3)
    # sigma on points: moments m'[S] = omega^{t.S} m[pi S]  <=>  point x -> x' with x'_{pi(j)}... derive: sum_{i in S} x'_i = t.S + sum_{i in S} x_{pi(i)}
    for k in range(3):
        for (x, wt) in M0:
            xE = list(x[:m]); e = x[m]
            for _ in range(k):
                xE = [(xE[pi[i]] + t[i]) % 3 for i in range(m)]; e = (e + delta) % 3
            for bp in At[('S', k, e)]: add(bp + tuple(xE), wt)
    pts = {p: v for p, v in pts.items() if abs(v) > 1e-12}
    return sorted(pts), np.array([pts[p] for p in sorted(pts)])

if __name__ == "__main__":
    R = json.load(open(sys.argv[1])); Y = [tuple(x) for x in R[sys.argv[2]]]; w = int(sys.argv[3]); tl = float(sys.argv[4])
    si = int(sys.argv[5]) if len(sys.argv) > 5 else -1; kmax = int(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[6] != '-' else None
    h, K = slice_h(Y, w); syms = [s for s in symmetries(h, K) if s[2] != 0 or any(s[0][i] != i for i in range(len(s[0]))) or any(s[1])]
    print(f"Y={sys.argv[2]}({len(Y)}) w={w}: {len(syms)} nontrivial symmetries; first: {syms[:4]}", flush=True)
    if si < 0: sys.exit()
    sym = syms[si]; t0 = time.time()
    M0, res = solve_M0(h, K, sym, tl, kmax)
    print(f"  sym={sym}: status={res.status} bound={getattr(res,'mip_dual_bound',None)} t={time.time()-t0:.0f}s", flush=True)
    if M0 is None: print("  no M0"); sys.exit()
    T, c = assemble(Y, w, M0, sym)
    from cmilp import check
    err, _ = check(T)
    print(f"  |M0|={len(M0)} -> rule n={len(T[0])} size={len(T)} (= {len(Y)} + 6*{len(M0)}) err={err:.1e}", flush=True)
    if err < 1e-9 and len(sys.argv) > 8:
        out = json.load(open(sys.argv[7])) if os.path.exists(sys.argv[7]) else {}
        out[sys.argv[8]] = [list(p) for p in T]; json.dump(out, open(sys.argv[7], "w"))
