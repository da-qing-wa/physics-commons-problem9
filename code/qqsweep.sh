#!/bin/bash
for tw in tA tAB:22222222 tAB:11111111 tAB:22220000 tAB:00002222 tAB:22221111 tAB:00000000; do
  for s in 0 1; do timeout 200 python3 qq.py 0 $s $tw 150; done
done
