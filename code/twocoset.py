"""Search H (r x n over GF(3)) and y with: for all nonzero s in {0,1}^n, (H s, y.s) not in {(0,0),(0,2)} (mod 3).
Then T = K u (u+K), K = rowspace(H) (as exponents of omega), gives a cubature rule of size 2*3^r."""
import numpy as np, sys, itertools
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 0)
n, r, trials = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
cube = np.array(list(itertools.product(range(2), repeat=n)))[1:].T     # (n, 2^n - 1)
B = 20000
found = 0
for it in range(trials // B):
    H = rng.integers(0, 3, size=(B, r + 1, n))      # last row = y
    S = np.einsum('brn,ns->brs', H, cube) % 3        # (B, r+1, 2^n-1)
    zeroH = np.all(S[:, :r, :] == 0, axis=1)         # (B, 2^n-1)
    bad = zeroH & (S[:, r, :] != 1)
    good = np.flatnonzero(~bad.any(axis=1))
    for g in good:
        Hg = H[g]
        # require rank(H) = r (else cost smaller... fine either way, report rank)
        found += 1
        if found <= 3:
            print("FOUND H,y =\n", Hg, flush=True)
    if found: break
print("n", n, "r", r, "found", found, "after", (it + 1) * B, "trials")
