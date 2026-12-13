"""C(s*h) = sum_e R(1 + 3 s omega^e h) for a rule's slice function h (s=+1: Y itself, s=-1: the partner X).
Usage: conj.py rules.json key w s tl"""
import sys, json, numpy as np
from grade import slice_h
from cmilp import solve, check
from cub import pts as allpts, OM
R = json.load(open(sys.argv[1])); Y = [tuple(x) for x in R[sys.argv[2]]]; w = int(sys.argv[3]); s = float(sys.argv[4]); tl = float(sys.argv[5])
h, K = slice_h(Y, w); m = K.shape[1]; cand = [tuple(int(v) for v in p) for p in allpts(m)]
tot = 0
for e in range(3):
    tg = 3 * s * OM ** e * h; tg[0] += 1
    T, out = solve(cand, tl=tl, target=tg)
    print(f"  e={e}: R <= {len(T) if T else None} (bound {out['bound']:.1f}, status {out['status']})", flush=True); tot += len(T) if T else 999
print(f"{sys.argv[2]} w={w} s={s:+.0f}: C = {tot}")
