#!/usr/bin/env python3
import sys

cur = None
s = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split("\t")
    if len(parts) != 2:
        continue

    k = parts[0]
    try:
        v = int(parts[1])
    except:
        continue

    if cur is None:
        cur = k
        s = v
    elif k == cur:
        s += v
    else:
        sys.stdout.write(cur + "\t" + str(s) + "\n")
        cur = k
        s = v

if cur is not None:
    sys.stdout.write(cur + "\t" + str(s) + "\n")
