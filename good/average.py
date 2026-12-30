# One exam can be lucky. So hold 200 exams, each with a different mix.
import sys
from random import Random
from fruit import read
from near import count_right

fruit = read(sys.argv[1])
print("  k   hidden, on average")
for k in [int(x) for x in sys.argv[2].split(",")]:
    total = 0
    for number in range(1, 201):
        mix = fruit[:]
        Random(number).shuffle(mix)
        total = total + count_right(mix[60:], mix[:60], k)
    print(f"{k:3}   {total / 200:.1f} of 30")
