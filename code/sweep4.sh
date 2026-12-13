#!/bin/bash
# usage: sweep4.sh rules.json key nw out.log tl
for w in $(seq 0 $(($3-1))); do for k in none 0 1 2; do
  echo "== w=$w kill=$k"; python3 blockext4.py $1 $2 $w $k $5 400 ../runs/ext4_best.json ${2}_w${w}_k${k} | grep -E "BEST|symmetries|infeasible" | head -3
done; done > $4 2>&1
