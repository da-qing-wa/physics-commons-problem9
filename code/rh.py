"""R(h) for slice functions of a rule (lower bound |Y| + 6 R(h) for the V4 block family). Usage: rh.py rules.json key tl [w...]"""
import sys, json, numpy as np
from grade import slice_h
from cmilp import solve, check
from cub import pts as allpts
R = json.load(open(sys.argv[1])); Y = [tuple(x) for x in R[sys.argv[2]]]; tl = float(sys.argv[3])
ws = [int(x) for x in sys.argv[4:]] or range(len(Y[0]))
for w in ws:
    h, K = slice_h(Y, w); m = K.shape[1]
    tg = h / h[np.argmax(np.abs(h))]
    cand = [tuple(int(v) for v in p) for p in allpts(m)]
    T, out = solve(cand, tl=tl, target=tg)
    print(f"{sys.argv[2]} |Y|={len(Y)} w={w}: R(h) <= {len(T) if T else None}, bound {out['bound']:.1f}, status {out['status']}", flush=True)
