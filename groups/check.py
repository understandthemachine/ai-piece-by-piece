# Only now do we look at the real names.
import sys
from collections import Counter
from groups import find_groups

names = open("names.txt").read().split()
k, start = int(sys.argv[1]), int(sys.argv[2])
centers, member = find_groups(k, start)
for c in range(k):
    inside = Counter(n for n, m in zip(names, member) if m == c)
    print(f"Group {c + 1}:", ", ".join(f"{count} {n}" for n, count in inside.most_common()))
