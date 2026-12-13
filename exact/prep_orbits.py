"""Convert the 9- and 10-point rule lists to point-code arrays and compute orbit representatives under
G4 = translations x S4 (used by stage5c.py)."""
import json, numpy as np
from symm import code, canon
L9 = np.array([code([tuple(p) for p in U], 4) for U in json.load(open('rules_n4_9.json'))])
L10 = np.array([code([tuple(p) for p in U], 4) for U in json.load(open('rules_n4_10full.json'))])
u9, u10 = np.unique(canon(L9, 4), axis=0), np.unique(canon(L10, 4), axis=0)
print(f"L9: {len(L9)} rules, {len(u9)} orbits under translations x S4; L10full: {len(L10)} sets, {len(u10)} orbits")
np.save('L9.npy', L9); np.save('L10.npy', L10); np.save('L9_reps.npy', u9); np.save('L10_reps.npy', u10)
