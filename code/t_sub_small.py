import numpy as np, sys
from stab import *
from rules import *
entries = []
# m=1: |0>, |1>
entries.append({"m": 1, "states": [(0, [], [], []), (1, [], [], [])]})
# m=4 via the diagonal rule {(0,0),(1,1),(2,2)}
st, sign, r = check_rule([(0, 0), (1, 1), (2, 2)]); print("m=4 rule residual", r, "sign", sign)
entries.append({"m": 4, "states": st})
write_submission(sys.argv[1], entries)
