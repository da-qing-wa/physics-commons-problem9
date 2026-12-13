#!/bin/bash
# usage: runseq.sh queuefile logfile   (runs lines sequentially; each line is "script args..." with shell quoting)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
while IFS= read -r line; do
  [ -z "$line" ] && continue
  echo "### $line" >> "$2"
  bash -c "timeout 1700 python3 -u $line" >> "$2" 2>&1
done < "$1"
