"""R(1 + gamma z^[n]) (GHZ-type targets) by MILP. Usage: ghz.py n gamma(+1|-1) tl [gens...]"""
import sys, json, numpy as np
from cmilp import *
n = int(sys.argv[1]); g = float(sys.argv[2]); tl = float(sys.argv[3])
gens = [parse(x) for x in sys.argv[4:]]
cand = [tuple(int(v) for v in p) for p in allpts(n)]
K = bins(n); target = np.zeros(len(K), complex); target[0] = 1; target[-1] = g
T, out = solve(cand, gens, tl=tl, target=target)
print(f"GHZ n={n} gamma={g:+.0f} gens={sys.argv[4:]}", out, flush=True)
if T:
    err, c = check(T, target); print(f"  size={len(T)} err={err:.1e} T={T}", flush=True)
