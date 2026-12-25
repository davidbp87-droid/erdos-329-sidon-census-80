#!/bin/sh
# Clean-copy test: rebuild from source, rerun n=60, compare row; verify CSV.
set -e
cd "$(dirname "$0")"
gcc -O3 -o census329 census329.c
gcc -O3 -o verify329b verify329b.c
nice -n 10 ./census329 60 | tail -1 > /tmp/census329_60.txt
grep -q "^60,58779855,10,1,60,1770,33350,423350,3440844,15341838,27707846,11500722,330056,18$" /tmp/census329_60.txt
nice -n 10 ./verify329b 60 | grep -q "^60,58779855,10,"
python3 verify329.py census329_80.csv
echo "run.sh PASS"
