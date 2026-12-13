#!/bin/bash
# n=6 symmetric MILPs, one translation generator per run (types by counts of 1s and 2s, up to perm/negation)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1
for g in t:1,1,1,1,1,1 t:1,1,1,1,1,2 t:1,1,1,1,2,2 t:1,1,1,2,2,2 t:1,1,1,1,1,0 t:1,1,1,1,2,0 t:1,1,1,2,2,0 \
         t:1,1,1,1,0,0 t:1,1,1,2,0,0 t:1,1,2,2,0,0 t:1,1,1,0,0,0 t:1,1,2,0,0,0 t:1,1,0,0,0,0 t:1,2,0,0,0,0; do
  timeout 1300 python3 -u cub_sym.py 6 1200 $g
done
