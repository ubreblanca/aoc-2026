from collections import defaultdict
from functools import reduce

with open("input") as f:
    xs = [int(x) for x in f]

counts = defaultdict(int)
for x in xs:
    counts[x] += 1

s = sorted(counts.items(), key=lambda c: c[1], reverse=True)
top3 = [x[0] for x in s[0:3]]
bot3 = [x[0] for x in s[-3:]]
print(reduce(lambda x, y: x * y, top3, 1))
print(reduce(lambda x, y: x * y, bot3, 1))
