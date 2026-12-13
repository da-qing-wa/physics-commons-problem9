import json, numpy as np
from cub import *
R = json.load(open('../results/rules.json'))
for key in ['10','12']:
    T = [tuple(t) for t in R[key]]; c, err = weights(T)
    print(key, len(T), 'err', err)
    K, f = fourier(T, c)
    z = np.abs(f) < 1e-9
    print(' #k with hat=0:', z.sum(), 'of', len(K))
    # classify nonzero k by pattern of entries
    from collections import Counter
    cnt = Counter(); cz = Counter()
    for k, zz in zip(K, z):
        sig = (sum(k==0), sum(k==1), sum(k==2))
        (cz if zz else cnt)[sig] += 1
    print(' zero by (n0,n1,n2):', sorted(cz.items()))
    print(' nonzero by (n0,n1,n2):', sorted(cnt.items()))
