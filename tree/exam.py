# How many questions in a row are best? The fair exam from episode 4.
from random import Random
from fruit import read
from tree import grow, guess

fruit = read("orchard.txt")

def right(tree, group):
    return sum(guess(tree, f) == f[2] for f in group)

print("questions   practice    hidden, on average")
for levels in (0, 1, 2, 3, 4, 6, 8, 12):
    p = h = 0
    for number in range(1, 101):
        mix = fruit[:]
        Random(number).shuffle(mix)
        tree = grow(mix[:60], levels)
        p += right(tree, mix[:60])
        h += right(tree, mix[60:])
    print(f"{levels:5}      {p / 100:4.1f} of 60   {h / 100:4.1f} of 30")
