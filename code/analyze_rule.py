"""Analyze a cubature rule T (list of tuples in Z_3^n): weights, slices, translation stabilizer; build states & test.
Usage: analyze_rule.py "<python list of tuples>" [out_json_for_submission_entry]"""
import numpy as np, sys, ast, itertools, json
from cubature import moment_matrix
from rules import check_rule
from stab import anf_to_json

T = [tuple(t) for t in ast.literal_eval(sys.argv[1])]
n = len(T[0]); m = 2 * n
pts, A = moment_matrix(n)
idx = {tuple(p): i for i, p in enumerate(pts)}
cols = [idx[t] for t in T]
e = np.zeros(A.shape[0]); e[0] = 1
c, *_ = np.linalg.lstsq(A[:, cols], e, rcond=None)
print("n", n, "|T|", len(T), "residual", np.linalg.norm(A[:, cols] @ c - e))
print("weights |c|:", np.round(np.abs(c), 4))
print("rank of A_T:", np.linalg.matrix_rank(A[:, cols], tol=1e-9))
for p in range(n):
    print("coord", p, "slice sizes", [sum(1 for t in T if t[p] == x) for x in range(3)])
Ts = set(T)
stab = [v for v in itertools.product(range(3), repeat=n) if any(v) and all(tuple((a + b) % 3 for a, b in zip(t, v)) in Ts for t in T)]
print("translation stabilizer size", len(stab) + 1, stab[:5])
st, sign, r = check_rule(T)
print("as states on m =", m, "qubits: lstsq residual", r, "sign", sign)
if st is not None and len(sys.argv) > 2:
    json.dump({"m": m, "states": [anf_to_json(m, a) for a in st]}, open(sys.argv[2], "w"))
    print("wrote", sys.argv[2])
