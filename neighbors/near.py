# Guess a fruit by looking at the ones closest to it.
import sys
from collections import Counter
from math import sqrt
from fruit import read

def distance(a, b):
    across = a[0] - b[0]
    up = a[1] - b[1]
    if "fair" in sys.argv:
        across = across / 250      # the heaviest our scale can show
        up = up / 10               # the sweetest a fruit can be
    return sqrt(across ** 2 + up ** 2)

fruit = read(sys.argv[1])
new = (float(sys.argv[2]), float(sys.argv[3]))
k = int(sys.argv[4])

fruit.sort(key=lambda f: distance(new, f))
votes = Counter()

for f in fruit[:k]:
    print(f"{f[2]:6} {f[0]:4} g  sweetness {f[1]}  distance {distance(new, f):.2f}")
    votes[f[2]] += 1

print("Votes:", ", ".join(f"{name} {n}" for name, n in votes.most_common()))
print("My guess:", votes.most_common(1)[0][0])
