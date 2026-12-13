"""Run cmilp.solve on a structured candidate set. spec: comma list of blocks 'Q' (Q4, 4 coords) or 'Z' (one free
coord). Usage: runq.py spec timelimit [kmax] [gens...]"""
import sys, json, time, os
from cmilp import *
spec = sys.argv[1].split(','); tl = float(sys.argv[2])
kmax = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != '-' else None
gens = [parse(g) for g in sys.argv[4:]] if len(sys.argv) > 4 else []
blocks = [Q4() if s == 'Q' else [(a,) for a in range(3)] for s in spec]
cand = product_sets(*blocks)
n = len(cand[0])
print(f"spec={spec} n={n} cand={len(cand)} kmax={kmax} gens={sys.argv[4:]}", flush=True)
T, out = solve(cand, gens, tl=tl, kmax=kmax)
if T is None: print("none", out, flush=True); sys.exit()
err, c = check(T)
print(f"size={len(T)} err={err:.1e} {out}", flush=True)
print("T=" + json.dumps(T), flush=True)
if err < 1e-9:
    os.makedirs('../runs', exist_ok=True)
    json.dump(T, open(f"../runs/q_{'_'.join(spec)}_{len(T)}.json", "w"))
