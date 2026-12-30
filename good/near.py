# Nearest neighbors from episode 3, as a part that other programs can use.
from collections import Counter
from math import sqrt

def distance(a, b):
    across = (a[0] - b[0]) / 250
    up = (a[1] - b[1]) / 10
    return sqrt(across ** 2 + up ** 2)

def guess(new, examples, k):
    closest = sorted(examples, key=lambda f: distance(new, f))[:k]
    votes = Counter(f[2] for f in closest)
    return votes.most_common(1)[0][0]

def count_right(questions, examples, k):
    """Ask about every fruit, and count the right answers."""
    right = 0
    for f in questions:
        if guess(f, examples, k) == f[2]:
            right = right + 1
    return right
