#!/bin/bash
# usage: runqueue.sh queuefile logfile parallel
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
xargs -P "$3" -L 1 -I{} bash -c 'timeout 1700 python3 -u {} 2>&1 | sed "s|^|[{}] |"' < "$1" >> "$2"
