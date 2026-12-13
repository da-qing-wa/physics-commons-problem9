#!/bin/bash
for t in 222222222 222222220 222222221 111111112; do for s in 1 0; do timeout 700 python3 qq.py 1 $s tAB:$t 600; done; done
for t in 2222222200 2222222220 2222222222 2222222221 2222222212; do for s in 1 0; do timeout 700 python3 qq.py 2 $s tAB:$t 600; done; done
