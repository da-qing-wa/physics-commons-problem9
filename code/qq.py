"""Q4 x Q4 (x Z3^nz) MILP with V4 x V4, optional block swap and twisted 3-cycles.  Blocks: coords 0-3 and 4-7.
Usage: qq.py nz swap tw tl [kmax]   tw: 'none' | 'tA' (3-cycle on block A only, translation on A) | 'tAB:<t>'
 (simultaneous 3-cycle on both blocks; t = 9+..-digit translation string over all n coords, e.g. 22222222 or 222222220)"""
import sys, itertools, json, numpy as np
from cmilp import Q4, solve, check
nz, swap, tw, tl = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4])
kmax = int(sys.argv[5]) if len(sys.argv) > 5 else None
n = 8 + nz; Q = [tuple(int(v) for v in q) for q in Q4()]
cand = [a + b + z for a in Q for b in Q for z in itertools.product(range(3), repeat=nz)]
idn = list(range(n))
def perm(blockA=None, blockB=None, extra=None):
    p = idn[:]
    if blockA: p[0:4] = blockA
    if blockB: p[4:8] = [4 + v for v in blockB]
    return p
gens = [('p', perm(blockA=[1, 0, 3, 2])), ('p', perm(blockA=[2, 3, 0, 1])), ('p', perm(blockB=[1, 0, 3, 2])), ('p', perm(blockB=[2, 3, 0, 1]))]
if swap: gens.append(('p', [4, 5, 6, 7, 0, 1, 2, 3] + list(range(8, n))))
if tw == 'tA':
    gens.append(('g', (perm(blockA=[0, 2, 3, 1]), [2, 2, 2, 2] + [0] * (n - 4))))
elif tw.startswith('tAB:'):
    t = [int(c) for c in tw[4:]]; assert len(t) == n
    gens.append(('g', (perm(blockA=[0, 2, 3, 1], blockB=[0, 2, 3, 1]), t)))
T, out = solve(cand, gens, tl=tl, kmax=kmax)
tag = f"qq_nz{nz}_s{swap}_{tw.replace(':', '')}"
print(tag, out, flush=True)
if T:
    err, c = check(T); print(f"  size={len(T)} err={err:.1e} gamma={np.log2(len(T))/(2*n):.5f}", flush=True)
    if err < 1e-9: json.dump(T, open(f"../runs/{tag}_{len(T)}.json", "w"))
