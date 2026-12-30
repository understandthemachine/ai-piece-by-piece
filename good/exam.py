# Hide some of the fruit, learn from the rest, then ask about both.
import sys
from random import Random
from fruit import read
from near import count_right

fruit = read(sys.argv[1])
if "mixed" in sys.argv:
    # The number chooses the mix. The same number gives the same mix every time.
    Random(int(sys.argv[4])).shuffle(fruit)

practice = fruit[:60]
hidden = fruit[60:]

print("  k   practice     hidden")
for k in [int(x) for x in sys.argv[2].split(",")]:
    p = count_right(practice, practice, k)
    h = count_right(hidden, practice, k)
    print(f"{k:3}   {p:2} of {len(practice)}   {h:2} of {len(hidden)}")
