"""Try every symmetry for the relaxed block extension (blockext3); report sizes. Usage: allsym.py rules.json key w tl [kmax]"""
import sys, json, numpy as np
from blockext3 import symmetries, solve_M0, assemble, slice_h
from cmilp import check
R = json.load(open(sys.argv[1])); Y = [tuple(x) for x in R[sys.argv[2]]]; w = int(sys.argv[3]); tl = float(sys.argv[4])
kmax = int(sys.argv[5]) if len(sys.argv) > 5 else None
h, K = slice_h(Y, w)
syms = [s for s in symmetries(h, K) if s[2] != 0 or list(s[0]) != list(range(len(s[0]))) or any(s[1])]
best = None
for s in syms:
    M0, res = solve_M0(h, K, s, tl, kmax)
    if M0 is None: print(s, 'none', res.status, flush=True); continue
    T, c = assemble(Y, w, M0, s); err, _ = check(T)
    print(s, f"|M0|={len(M0)} bound={res.mip_dual_bound:.1f} size={len(T)} err={err:.0e}", flush=True)
    if err < 1e-9 and (best is None or len(T) < len(best[0])): best = (T, s)
if best:
    print("BEST", len(best[0]), best[1])
    json.dump([list(p) for p in best[0]], open(f"../runs/best_{sys.argv[2]}_w{w}_{len(best[0])}.json", "w"))
