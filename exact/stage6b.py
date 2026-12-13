"""n=6, size 23 (N(5)=15 => slices (8,8,7) in every coordinate; the 7-slice C with each 8-slice is a disjoint 15-rule;
the 8-slices overlap in <= 1).  WLOG (G5 acting on coords 1-5) A u C is a class representative U1; U2 = B u C ranges
over ALL 15-rules containing C, found as g(R) for reps R and g in G5 with g(D) = C (D a 7-subset of R).
Both placements (A,B) -> (0,1) and (1,0); C at 2.  Filter: slices {7,8,8} in coords 1-5.  Then rigorous test."""
import itertools, time, numpy as np
from collections import Counter, defaultdict
from symm import code, decode, canon
from rankp import table, maybe_rule
from qw import classify
t0 = time.time()
reps = np.load('L15_reps.npy'); Xr = [decode(r, 5) for r in reps]
perms = list(itertools.permutations(range(5))); w5 = 3 ** np.arange(5)
comb = np.array(list(itertools.combinations(range(15), 7)))
allD = np.concatenate([np.sort(r[comb], 1) for r in reps]); owner = np.repeat(np.arange(len(reps)), len(comb))
canD = canon(allD, 5); print('7-subsets', len(allD), f'{time.time()-t0:.0f}s', flush=True)
byc = defaultdict(list)
for i, c in enumerate(map(tuple, canD)): byc[c].append(i)
def gmaps(D, C):
    """all (perm, t) with pi(D)+t = C as sets (codes)"""
    XD, XC = decode(D, 5), decode(C, 5); Cs = set(C.tolist()); out = []
    for p in perms:
        Y = XD[:, list(p)]
        for c in XC:
            t = (c - Y[0]) % 3; img = ((Y + t) % 3) @ w5
            if set(img.tolist()) == Cs: out.append((p, t))
    return out
cands = set(); npairs = nfilt = 0
for u, U1 in enumerate(reps):
    S1 = set(U1.tolist())
    for ci in range(len(comb)):
        C = np.sort(U1[comb[ci]]); A = S1 - set(C.tolist())
        for j in byc[tuple(canD[u * len(comb) + ci])]:
            R = reps[owner[j]]; D = allD[j]
            for p, t in gmaps(D, C):
                U2 = set((((decode(R, 5)[:, list(p)] + t) % 3) @ w5).tolist()); B = U2 - set(C.tolist())
                if len(B) != 8 or len(A & B) > 1: continue
                for a, b in ((0, 1), (1, 0)):
                    npairs += 1
                    S = [a + 3 * x for x in A] + [b + 3 * x for x in B] + [2 + 3 * x for x in C.tolist()]
                    X6 = decode(np.array(S), 6)
                    if any(sorted(Counter(X6[:, q].tolist()).values()) != [7, 8, 8] for q in range(1, 6)): nfilt += 1; continue
                    cands.add(tuple(sorted(S)))
    print(f'  rep {u+1}/{len(reps)}: pairs {npairs}, filtered {nfilt}, candidates {len(cands)} ({time.time()-t0:.0f}s)', flush=True)
cands = np.array(sorted(cands), dtype=np.int32).reshape(-1, 23)
surv = cands[maybe_rule(table(6), cands)] if len(cands) else cands
good = [S for S in surv if classify([tuple(int(v) for v in p) for p in decode(S, 6)], 6)[1]]
print(f"n=6 size 23: placements {npairs}, slice-filtered {nfilt}, candidates {len(cands)}, not rejected mod p {len(surv)}, exact 23-rules {len(good)} ({time.time()-t0:.0f}s)")
