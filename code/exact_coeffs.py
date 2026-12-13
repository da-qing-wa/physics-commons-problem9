"""Exact coefficients for a rule's states at any m via the checker's modular solver, then exact verification.
Usage: exact_coeffs.py rules.json key out_entry.json"""
import json, sys, time
from rules import check_rule
from compose import solve_block, coeff_strings, verify
from stab import anf_to_json
rules = json.load(open(sys.argv[1])); T = [tuple(t) for t in rules[sys.argv[2]]]
m = 2 * len(T[0])
st, sign, r = check_rule(T); assert st is not None, r
t = time.time(); co = solve_block(m, st)
ok, msg = verify(m, st, co)
print(f"m={m} states={len(st)} exact verify: {ok} {msg} ({time.time()-t:.1f}s)")
assert ok
json.dump({"m": m, "states": [anf_to_json(m, a) for a in st], "coefficients": coeff_strings(co)}, open(sys.argv[3], "w"))
