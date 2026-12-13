"""V4-symmetric (on every Q block) restricted MILP. spec like 'Q,Q,Z'. Usage: runv4.py spec tl [kmax]"""
import sys, json, os
from cmilp import *
spec = sys.argv[1].split(','); tl = float(sys.argv[2]); kmax = int(sys.argv[3]) if len(sys.argv) > 3 else None
blocks = [Q4() if s == 'Q' else [(a,) for a in range(3)] for s in spec]
cand = product_sets(*blocks); n = len(cand[0])
gens = []; off = 0
for s in spec:
    if s == 'Q':
        for P in ([1, 0, 3, 2], [2, 3, 0, 1]):
            perm = list(range(n)); perm[off:off+4] = [off + q for q in P]; gens.append(('p', perm))
        off += 4
    else: off += 1
T, out = solve(cand, gens, tl=tl, kmax=kmax)
print(f"spec={spec} n={n} cand={len(cand)}", out, flush=True)
if T:
    err, c = check(T); print(f"size={len(T)} err={err:.1e}\nT={json.dumps(T)}", flush=True)
    if err < 1e-9: json.dump(T, open(f"../runs/v4_{'_'.join(spec)}_{len(T)}.json", "w"))
