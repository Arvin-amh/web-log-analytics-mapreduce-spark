#!/usr/bin/env python3
import sys

cur = None
sum_bytes = 0
cnt = 0

for line in sys.stdin:
    line = line.rstrip("\n")
    if not line:
        continue
    parts = line.split("\t")
    if len(parts) != 3:
        continue

    k = parts[0]
    try:
        b = int(parts[1])
        c = int(parts[2])
    except:
        continue

    if cur is None:
        cur = k
        sum_bytes = b
        cnt = c
    elif k == cur:
        sum_bytes += b
        cnt += c
    else:
        avg = float(sum_bytes) / cnt if cnt else 0.0
        sys.stdout.write(cur + "\t" + ("%.6f" % avg) + "\n")
        cur = k
        sum_bytes = b
        cnt = c

if cur is not None:
    avg = float(sum_bytes) / cnt if cnt else 0.0
    sys.stdout.write(cur + "\t" + ("%.6f" % avg) + "\n")


