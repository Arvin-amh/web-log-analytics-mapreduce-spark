#!/usr/bin/env python3
import sys
import re

pat = re.compile(r'^\S+\s+\S+\s+\S+\s+\[([^\]]+)\]\s+"[^"]*"\s+\d{3}\s+(\S+)')

for line in sys.stdin:
    m = pat.match(line)
    if not m:
        continue

    ts = m.group(1)
    size = m.group(2)

    if size == "-" or size == "":
        continue
    try:
        size = int(size)
    except:
        continue

    i = ts.find(":")
    if i == -1 or i + 3 > len(ts):
        continue
    hour = ts[i+1:i+3]
    if len(hour) != 2 or not hour.isdigit():
        continue

    sys.stdout.write(hour + "\t" + str(size) + "\t1\n")
