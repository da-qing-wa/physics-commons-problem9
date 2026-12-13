#!/bin/bash
for key in c45002 c45202; do for w in 0 4 5 6; do for k in none 0 1 2; do
  echo "== $key w=$w kill=$k"; python3 blockext4.py ../runs/small_rules.json $key $w $k 30 60 ../runs/ext4_best.json ${key}_w${w}_k${k} | grep -E "BEST|symmetries|infeasible" | head -3
done; done; done
