import numpy as np, itertools
from stab import *
C, word = find_C(); print("C word", word)
F1 = face(1); print("C F ∝ F?", np.allclose(np.cross(C@F1, F1)[...] if False else abs(np.vdot(C@F1,F1))/np.linalg.norm(F1)**2, 1))
# eigen
print("C F / F =", (C@F1)/F1)
# m=4: GHZ-type states, C-orbit
m=4
best=[]
for axis in ["Z","X","Y"]:
  for t in range(4):
    v = np.zeros(16,complex); v[0]=1; v[15]=1j**t
    if axis=="X": v=apply_all(v,H,m)
    if axis=="Y": v=apply_all(apply_all(v,H,m),S,m)
    orb=[v, apply_all(v,C,m), apply_all(apply_all(v,C,m),C,m)]
    ok,r,c=check_vectors(m,orb)
    print(axis,t,ok,r)
