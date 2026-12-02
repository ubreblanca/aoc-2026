from collections import defaultdict
from functools import reduce

with open("input") as f:
    xs = [int(x) for x in f]

counts = defaultdict(int)
for x in xs:
    counts[x] += 1

top3 = [x[0] for x in sorted(counts.items(), key=lambda c: c[1], reverse=True)[0:3]]
print(reduce(lambda x, y: x * y, top3, 1))
