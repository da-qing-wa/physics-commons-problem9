"""Build submission/decompositions.json from verified pair-GHZ cubature rules (and products of them).
Each entry is checked numerically here; the official checker re-checks exactly."""
import json, sys, itertools
from rules import check_rule

def prod_rule(*rules):
    return [tuple(sum((list(p) for p in combo), [])) for combo in itertools.product(*rules)]

R1 = [(0,), (1,)]                           # N(1) = 2
R2 = [(0, 0), (1, 1), (2, 2)]               # N(2) = 3
RULES = {2: R1, 4: R2, 8: prod_rule(R2, R2), 12: prod_rule(R2, R2, R2)}
extra = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
for k, v in extra.items():
    RULES[int(k)] = [tuple(t) for t in v]

entries = [{"m": 1, "states": [{"shift": "0", "basis": []}, {"shift": "1", "basis": []}]}]
from stab import anf_to_json
for m in sorted(RULES):
    T = RULES[m]
    st, sign, r = check_rule(T)
    assert st is not None, (m, r)
    print(f"m={m}: {len(T)} states, float residual {r:.1e}")
    entries.append({"m": m, "states": [anf_to_json(m, a) for a in st]})
json.dump({"decompositions": entries}, open(sys.argv[1], "w"))
