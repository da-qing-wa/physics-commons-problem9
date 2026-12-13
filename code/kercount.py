"""Minimise y(H) = |ker H ∩ {0,1}^n| over r x n matrices H over GF(3) (exhaustive for small sizes, else annealing).
Usage: kercount.py n r [iters restarts seed]"""
import numpy as np, sys, itertools
n, r = int(sys.argv[1]), int(sys.argv[2])
cube = np.array(list(itertools.product(range(2), repeat=n))).T        # includes 0
def y(H): return int(np.sum(np.all((H @ cube) % 3 == 0, axis=0)))
if 3 ** (r * n) <= 2e6:
    best = None
    allH = np.array(list(itertools.product(range(3), repeat=r * n))).reshape(-1, r, n)
    ys = np.sum(np.all(np.einsum('brn,ns->brs', allH, cube) % 3 == 0, axis=1), axis=1)
    i = int(np.argmin(ys)); print(f"n={n} r={r} exhaustive min y = {ys[i]}  H={allH[i].tolist()}  cost=3^r*y={3**r*ys[i]}")
else:
    iters, restarts, seed = map(int, sys.argv[3:6]); rng = np.random.default_rng(seed); best = (10**9, None)
    for rs in range(restarts):
        H = rng.integers(0, 3, size=(r, n)); v = y(H); T = 3.0
        for it in range(iters):
            i, j = rng.integers(r), rng.integers(n); old = H[i, j]; H[i, j] = (old + rng.integers(1, 3)) % 3
            v2 = y(H)
            if v2 <= v or rng.random() < np.exp((v - v2) / T): v = v2
            else: H[i, j] = old
            T = max(0.05, T * 0.997)
        if v < best[0]:
            best = (v, H.copy()); print(f"n={n} r={r} restart {rs}: y={v} cost={3**r*v} H={H.tolist()}", flush=True)
