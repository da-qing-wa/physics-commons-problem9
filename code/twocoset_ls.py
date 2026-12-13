"""Local search (annealing) for two-coset rules: minimise #violations over (H,y)."""
import numpy as np, sys, itertools
n, r, iters, seed = map(int, sys.argv[1:5])
rng = np.random.default_rng(seed)
cube = np.array(list(itertools.product(range(2), repeat=n)))[1:].T
def viol(Hy):
    S = (Hy @ cube) % 3
    return int(np.sum(np.all(S[:r] == 0, axis=0) & (S[r] != 1)))
best = None
for restart in range(1000000):
    Hy = rng.integers(0, 3, size=(r + 1, n)); v = viol(Hy); T = 2.0
    for it in range(iters):
        i, j = rng.integers(r + 1), rng.integers(n)
        old = Hy[i, j]; Hy[i, j] = (old + rng.integers(1, 3)) % 3
        v2 = viol(Hy)
        if v2 <= v or rng.random() < np.exp((v - v2) / T): v = v2
        else: Hy[i, j] = old
        T = max(0.05, T * 0.999)
        if v == 0: break
    if best is None or v < best[0]:
        best = (v, Hy.copy()); print("restart", restart, "best viol", v, flush=True)
    if v == 0:
        print("FOUND\n", Hy, flush=True); break
