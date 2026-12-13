"""Build a rule Y on m+1 coords whose slices along the last coord are GHZ-type 1/3 + omega^c lam Z (Z = top monomial
on m coords), each slice realised optimally by MILP. Usage: ghzY.py m sign(+1|-1) out.json key"""
import sys, json, numpy as np
from cmilp import solve, check
from cub import bins, pts as allpts, OM
m = int(sys.argv[1]); sg = float(sys.argv[2])
K = bins(m); cand = [tuple(int(v) for v in p) for p in allpts(m)]
Y = []
for c in range(3):
    tg = np.zeros(len(K), complex); tg[0] = 1; tg[-1] = sg * OM ** c   # slice poly (x3): 1 + sg omega^c Z
    T, out = solve(cand, tl=120, target=tg); err, _ = check(T, tg); assert err < 1e-9
    Y += [t + (c,) for t in T]
err, _ = check(Y); print(m, sg, len(Y), err)
import os
d = json.load(open(sys.argv[3])) if os.path.exists(sys.argv[3]) else {}
d[sys.argv[4]] = [list(p) for p in Y]; json.dump(d, open(sys.argv[3], 'w'))
