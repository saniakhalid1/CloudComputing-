import sys
movie, total, count = None, 0, 0
for line in sys.stdin:
    m, r = line.strip().split("\t")
    if m != movie and movie:
        print(f"{movie}\t{total/count:.2f}")
        total, count = 0, 0
    movie, total, count = m, total + float(r), count + 1
print(f"{movie}\t{total/count:.2f}")
