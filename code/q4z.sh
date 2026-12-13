#!/bin/bash
# Q4 x Z^k with V4 + twisted 3-cycle, various translations (n=7, 8)
for t in 2222200 2222220 2222222 2222000 2222202 2222210; do timeout 400 python3 q3.py 1 3 none t$t 300; done
for t in 22222000 22222200 22222220 22222222 22222100 22222020; do timeout 700 python3 q3.py 1 4 none t$t 600; done
