"""n=3: all 7-point sets carrying a rule with all weights nonzero (brute force over C(27,7))."""
import itertools, json, time
from rankp import points
from common import resolve_full
P = points(3); t = time.time()
cands = [tuple(P[i] for i in c) for c in itertools.combinations(range(27), 7)]
good, ns = resolve_full(cands, 3)
print(f"n=3 size 7 full-support rules: {len(good)} (of {len(cands)} sets, {ns} not rejected mod p) ({time.time()-t:.0f}s)")
json.dump([list(map(list, S)) for S in good], open('rules_n3_7full.json', 'w'))
