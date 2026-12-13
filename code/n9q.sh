#!/bin/bash
for si in "$@"; do timeout 300 python3 blockext2.py ../results/rules.json 12 0 240 $si 15 ../runs/n9_114.json w0_s$si 2>&1 | grep -v "nontrivial symmetries"; done
