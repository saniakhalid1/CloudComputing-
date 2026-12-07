import sys
for line in sys.stdin:
    p = line.strip().split(",")
    if len(p) == 4:
        print(f"{p[1]}\t{p[2]}")
