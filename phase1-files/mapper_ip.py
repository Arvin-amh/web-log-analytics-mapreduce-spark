#!/usr/bin/env python3
import sys
import re

pat = re.compile(r'^(\S+)\s+\S+\s+\S+\s+\[([^\]]+)\]\s+"[^"]*"\s+\d{3}\s+(\S+)')

for line in sys.stdin:
    m = pat.match(line)
    if not m:
        continue
    ip = m.group(1)
    sys.stdout.write(ip + "\t1\n")
