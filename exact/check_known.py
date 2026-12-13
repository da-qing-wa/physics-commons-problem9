"""Positive controls: (1) all 81 translates of the product 9-rule {(a,a,b,b)} are in rules_n4_9.json;
(2) the unique class in L15_reps.npy contains the known 15-rule (../results/rules.json, key '10')."""
import json, itertools, numpy as np
from symm import code, canon
L9 = {frozenset(map(tuple, U)) for U in json.load(open('rules_n4_9.json'))}
base = [(a, a, b, b) for a in range(3) for b in range(3)]
tr = [frozenset(tuple((x + y) % 3 for x, y in zip(p, t)) for p in base) for t in itertools.product(range(3), repeat=4)]
print('translates of the product 9-rule found:', sum(T in L9 for T in tr), '/ 81')
k = np.sort(code([tuple(p) for p in json.load(open('../results/rules.json'))['10']], 5))
rep = np.load('L15_reps.npy'); print('15-rule classes:', len(rep), '; known 15-rule in the class:', np.array_equal(canon(k[None], 5)[0], rep[0]))
