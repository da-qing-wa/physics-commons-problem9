import sys, time
from cmilp import *
q = Q4()
for extra in (1, 2):
    cand = product_sets(q, *[[(a,) for a in range(3)]] * extra)
    t = time.time(); T = l1(cand, iters=10); print('l1', 4+extra, len(cand), len(T), f'{time.time()-t:.1f}s', flush=True)
    T, out = solve(cand, tl=300); print('milp', 4+extra, len(T) if T else None, out, flush=True)
