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
f = lambda xs: reduce(lambda x, y: x * y, xs, 1)
print(f(top3), f(bot3))
