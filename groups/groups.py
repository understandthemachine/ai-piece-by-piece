# K-Means: find groups in a list of fruit that has no names.
import sys
from math import sqrt
from random import Random

fruit = []
for line in open("fruit.txt"):
    weight, sweet = line.split()
    fruit.append((float(weight), float(sweet)))

def distance(a, b):
    return sqrt(((a[0] - b[0]) / 250) ** 2 + ((a[1] - b[1]) / 10) ** 2)

def nearest(f, centers):
    return min(range(len(centers)), key=lambda c: distance(f, centers[c]))

def middle(group):
    return (sum(f[0] for f in group) / len(group),
            sum(f[1] for f in group) / len(group))

def find_groups(k, start, show=False):
    centers = Random(start).sample(fruit, k)      # k fruits, picked by chance
    before = [None] * len(fruit)
    step = 0
    while True:
        member = [nearest(f, centers) for f in fruit]        # 1. join the nearest center
        if member == before:
            return centers, member
        step = step + 1
        moved = sum(a != b for a, b in zip(member, before))
        for c in range(k):                                   # 2. move to the middle
            group = [f for f, m in zip(fruit, member) if m == c]
            if group:
                centers[c] = middle(group)
        before = member
        if show:
            places = "   ".join(f"{w:3.0f} g / {s:.1f}" for w, s in centers)
            print(f"Step {step:2}:  {moved:2} changed group   {places}")

def spread(centers, member):
    return sum(distance(f, centers[m]) for f, m in zip(fruit, member))

if __name__ == "__main__":
    k, start = int(sys.argv[1]), int(sys.argv[2])
    centers, member = find_groups(k, start, show=True)
    for c in range(k):
        print(f"Group {c + 1}: {member.count(c)} fruits")
    print(f"All distances together: {spread(centers, member):.1f}")
