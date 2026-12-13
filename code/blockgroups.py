"""Emit cub_sym.py command lines for block-structured symmetry groups (twisted A4 on 4-blocks)."""
import sys
def perm_str(P): return ",".join(map(str, P))
def gens(n, blocks, twist_sets, swap=False):
    out = []
    for bi, B in enumerate(blocks):
        b0, b1, b2, b3 = B
        P = list(range(n)); P[b0], P[b1], P[b2], P[b3] = b1, b0, b3, b2; out.append("p:" + perm_str(P))
        P = list(range(n)); P[b0], P[b1], P[b2], P[b3] = b2, b3, b0, b1; out.append("p:" + perm_str(P))
        P = list(range(n)); P[b1], P[b2], P[b3] = b2, b3, b1
        t = [2 if j in twist_sets[bi] else 0 for j in range(n)]
        out.append(f'"g:{perm_str(P)}|{perm_str(t)}"')
    if swap and len(blocks) == 2:
        P = list(range(n))
        for a, b in zip(blocks[0], blocks[1]): P[a], P[b] = b, a
        out.append("p:" + perm_str(P))
    return " ".join(out)
cfgs = []
# n=6: block + 2 specials
for tw in ([0,1,2,3,4,5], [0,1,2,3,4], [0,1,2,3]):
    cfgs.append((6, [[0,1,2,3]], [tw], False))
# n=7: block + 3 specials
for tw in ([0,1,2,3,4,5,6], [0,1,2,3,4], [0,1,2,3]):
    cfgs.append((7, [[0,1,2,3]], [tw], False))
# n=8: two blocks
for tw in ([list(range(8))]*2, [[0,1,2,3],[4,5,6,7]]):
    for sw in (True, False):
        cfgs.append((8, [[0,1,2,3],[4,5,6,7]], tw, sw))
# n=9: two blocks + special 8
for tw in ([list(range(9))]*2, [[0,1,2,3,8],[4,5,6,7,8]], [[0,1,2,3],[4,5,6,7]]):
    for sw in (True, False):
        cfgs.append((9, [[0,1,2,3],[4,5,6,7]], tw, sw))
tl = sys.argv[1]
for n, blocks, tw, sw in cfgs:
    print(f"cub_sym.py {n} {tl} {gens(n, blocks, tw, sw)}")
