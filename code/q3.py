"""Q4^b (x Z3^nz) MILP with V4^b, block permutations S_b (or C_b), optional twisted 3-cycle on all blocks.
Usage: q3.py b nz bperm(S|C|none) tw tl [kmax] [M]   tw: none | t<digits over all n coords> (simultaneous 3-cycle (0,2,3,1) in every block + translation)"""
import sys, itertools, json, numpy as np
from cmilp import Q4, solve, check, orbits
b, nz, bp, tw, tl = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], float(sys.argv[5])
kmax = int(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[6] != '-' else None
M = float(sys.argv[7]) if len(sys.argv) > 7 else 4.0
n = 4 * b + nz; Q = [tuple(int(v) for v in q) for q in Q4()]
cand = [sum(qs, ()) + z for qs in itertools.product(Q, repeat=b) for z in itertools.product(range(3), repeat=nz)]
idn = list(range(n))
def blk(i, p):
    q = idn[:]; q[4*i:4*i+4] = [4*i + v for v in p]; return q
gens = []
for i in range(b): gens += [('p', blk(i, [1, 0, 3, 2])), ('p', blk(i, [2, 3, 0, 1]))]
def bperm(sigma):  # block i -> position sigma[i]
    q = idn[:]
    for i in range(b):
        for j in range(4): q[4*sigma[i]+j] = 4*i + j
    return q
if bp in ('S', 'C') and b > 1:
    gens.append(('p', bperm([(i + 1) % b for i in range(b)])))
    if bp == 'S': gens.append(('p', bperm([1, 0] + list(range(2, b)))))
if tw.startswith('t'):
    t = [int(c) for c in tw[1:]]; assert len(t) == n
    q = idn[:]
    for i in range(b): q[4*i:4*i+4] = [4*i + v for v in [0, 2, 3, 1]]
    gens.append(('g', (q, t)))
print(f"b={b} nz={nz} n={n} cand={len(cand)} bperm={bp} tw={tw} orbits={len(orbits(cand, gens))}", flush=True)
if tl <= 0: sys.exit()
T, out = solve(cand, gens, tl=tl, kmax=kmax, M=M)
tag = f"q3_b{b}_nz{nz}_{bp}_{tw}"
print(tag, out, flush=True)
if T:
    err, c = check(T); print(f"  size={len(T)} err={err:.1e} gamma={np.log2(len(T))/(2*n):.5f}", flush=True)
    if err < 1e-9: json.dump(T, open(f"../runs/{tag}_{len(T)}.json", "w"))
