"""n=3, rigorous: no rule on <= 5 points; list all 6-point supports with independent columns and e in span."""
import itertools, json, time, numpy as np
from rankp import table, points, maybe_rule
from qw import classify
n = 3; tab = table(n); P = points(n); log = []
for k in range(1, 7):
    I = np.array(list(itertools.combinations(range(27), k))); surv = I[maybe_rule(tab, I)]
    good = []; dep = 0
    for s in surv:
        rA, ins = classify([P[i] for i in s], n)
        if ins and rA == k: good.append([P[i] for i in s])
        elif ins: dep += 1
    msg = f"n=3 size {k}: {len(I)} sets, {len(surv)} not rejected mod p, exact: {len(good)} independent supports with e in span, {dep} dependent with e in span"
    print(msg, flush=True); log.append(msg)
    if k == 6: json.dump(good, open('rules_n3_6.json', 'w'))
