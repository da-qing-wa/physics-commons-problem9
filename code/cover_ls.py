"""Covering construction for cubature rules on mu_3^n.
Find H (r x n) and u_1..u_q over GF(3) such that every nonzero s in {0,1}^n has H s != 0 or u_j . s == 1 for some j.
Rule = uniform on K=rowspace(H) convolved with two-point measures on {0, u_j}: size <= 3^r 2^q.
Usage: cover_ls.py n r q iters seed maxrestarts"""
import numpy as np, sys, itertools, json, time
n, r, q, iters, seed, maxr = map(int, sys.argv[1:7])
rng = np.random.default_rng(seed)
cube = np.array(list(itertools.product(range(2), repeat=n)))[1:].T          # (n, 2^n-1)
def viol(Hu):
    S = (Hu @ cube) % 3
    covered = np.zeros(cube.shape[1], bool)
    if r: covered |= np.any(S[:r] != 0, axis=0)
    if q: covered |= np.any(S[r:] == 1, axis=0)
    return int((~covered).sum())
best = None; t0 = time.time()
for restart in range(maxr):
    Hu = rng.integers(0, 3, size=(r + q, n)); v = viol(Hu); T = 2.0
    for it in range(iters):
        i, j = rng.integers(r + q), rng.integers(n)
        old = Hu[i, j]; Hu[i, j] = (old + rng.integers(1, 3)) % 3
        v2 = viol(Hu)
        if v2 <= v or rng.random() < np.exp((v - v2) / T): v = v2
        else: Hu[i, j] = old
        T = max(0.05, T * 0.998)
        if v == 0: break
    if best is None or v < best:
        best = v; print(f"restart {restart} best viol {v} ({time.time()-t0:.0f}s)", flush=True)
    if v == 0:
        print("FOUND", json.dumps({"n": n, "r": r, "q": q, "H": Hu[:r].tolist(), "U": Hu[r:].tolist()}), flush=True)
        break
