"""Exhaustive covering check for small n: for every check-row set H (r=0 or 1, up to coordinate permutation and
scaling), decide whether q binary checks u (u.s == 1) can cover U_H = {s != 0 in {0,1}^n : H s == 0}.
Usage: cover_exh.py n r q"""
import numpy as np, sys, itertools
n, r, q = map(int, sys.argv[1:4])
cube = np.array(list(itertools.product(range(2), repeat=n)))[1:]              # (2^n-1, n)
allu = np.array(list(itertools.product(range(3), repeat=n)))                  # (3^n, n)
if r == 0:
    Hs = [np.zeros((0, n), int)]
else:
    assert r == 1
    Hs = []
    for c0 in range(n + 1):                    # type: counts of 0,1,2 (row scaling swaps 1<->2)
        for c1 in range(n - c0 + 1):
            c2 = n - c0 - c1
            if c1 < c2: continue
            Hs.append(np.array([[0] * c0 + [1] * c1 + [2] * c2]))
found = False
for H in Hs:
    U = cube[np.all((cube @ H.T) % 3 == 0, axis=1)]
    if len(U) == 0:
        print("H", H.tolist(), "already a full rule"); found = True; continue
    cov = ((allu @ U.T) % 3 == 1)                                              # (3^n, |U|)
    w = np.array([1 << i for i in range(len(U))], dtype=object)
    masks = np.array([int(sum(int(x) for x in w[row])) for row in cov], dtype=object)
    full = (1 << len(U)) - 1
    ms = sorted(set(masks.tolist()), key=lambda x: -bin(x).count("1"))
    # remove dominated masks quickly (keep maximal)
    maximal = []
    for mk in ms:
        if not any((mk | o) == o for o in maximal): maximal.append(mk)
    ok = None
    for combo in itertools.combinations_with_replacement(range(len(maximal)), q):
        acc = 0
        for i in combo: acc |= maximal[i]
        if acc == full: ok = combo; break
    print("H", H.tolist(), "|U|", len(U), "maximal masks", len(maximal), "->", "COVERABLE" if ok else "no", flush=True)
    found |= ok is not None
print("n", n, "r", r, "q", q, "any:", found)
