"""Group-block MILP: block coords with a permutation group G (here Z_2^k acting regularly by XOR on 2^k coords),
candidate block points = those with stabiliser of size >= smin, times free coords (nz of them) or optional extra
group gens. Weights constant on G-orbits. Usage: gblock.py k smin nz tl [kmax]"""
import sys, itertools, json, numpy as np
from cmilp import solve, check
k, smin, nz, tl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
kmax = int(sys.argv[5]) if len(sys.argv) > 5 else None
b = 2 ** k
G = [[i ^ v for i in range(b)] for v in range(b)]
blockpts = []
for x in itertools.product(range(3), repeat=b):
    st = sum(1 for g in G if all(x[g[i]] == x[i] for i in range(b)))
    if st >= smin: blockpts.append(x)
cand = [bp + z for bp in blockpts for z in itertools.product(range(3), repeat=nz)]
n = b + nz
gens = [('p', g + list(range(b, n))) for g in G[1:]]
print(f"k={k} block={b} smin={smin} blockpts={len(blockpts)} nz={nz} n={n} cand={len(cand)}", flush=True)
T, out = solve(cand, gens, tl=tl, kmax=kmax)
print(out, flush=True)
if T:
    err, c = check(T); print(f"size={len(T)} err={err:.1e} gamma={np.log2(len(T))/(2*n):.5f}", flush=True)
    if err < 1e-9: json.dump(T, open(f"../runs/gblock_k{k}_s{smin}_z{nz}_{len(T)}.json", "w"))
