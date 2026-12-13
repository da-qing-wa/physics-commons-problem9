#!/bin/bash
# Exact computer-assisted proofs N(3)=6, N(5)=15 (15-rule unique up to translations x permutations), N(6)=24.
# Single-threaded; total ~70 min on one core (stage3b ~17 min, stage4b ~40 min). Requires gcc, numpy, scipy (not for proofs).
set -e
gcc -O3 -shared -fPIC -o librankp.so rankp.c
python3 stage3.py            # n=3: no rule on <=5 points; all 837 6-rules            -> rules_n3_6.json
python3 stage4.py            # n=4: all 675 9-rules                                     -> rules_n4_9.json
python3 stage5.py            # n=5: no 14-point rule                (N(5)=15)
python3 stage3b.py           # n=3: 7-point full-support rules (17496)                  -> rules_n3_7full.json
python3 stage4b.py           # n=4: 10-point full-support rules (204363)                -> rules_n4_10full.json
python3 prep_orbits.py       # orbit reps under translations x S4
python3 stage5c.py           # n=5: all 15-rules: one class up to translations x S5     -> L15_reps.npy
python3 stage6b.py           # n=6: no 23-point rule               (N(6)=24)
python3 stage6b_nofilter.py  # same without the slice-size filter (cross-check)
python3 check_known.py       # positive controls
