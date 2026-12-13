import sys, numpy as np
from cmilp import *
for n in range(1, 5):
    cand = [tuple(int(v) for v in p) for p in allpts(n)]; K = bins(n)
    tg = np.zeros(len(K), complex); tg[-1] = 1
    T, out = solve(cand, tl=120, target=tg)
    print('monomial n=%d' % n, len(T) if T else None, out['status'], round(out['bound'] or 0, 2), flush=True)
