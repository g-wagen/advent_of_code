puzzle_input = None
from collections import defaultdict

with open("d1i.txt", "r") as f:
    puzzle_input = [int(_.replace("\n", "")) for _ in f.readlines()]

counts = defaultdict(int)

for item in puzzle_input:
    counts[item] += 1

counts = dict(sorted(counts.items(), reverse=True, key=lambda x: x[1]))
d1p1 = 1

for i, item in enumerate(counts.items()):
    if i < 3:
        d1p1 *= item[0]

print(d1p1)

d1p2 = 1

for i, item in enumerate([_ for _ in counts.items()][::-1]):
    if i < 3:
        d1p2 *= item[0]

print(d1p2)
