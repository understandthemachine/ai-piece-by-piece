# The program finds the number by itself.
import sys
from fruit import read, guess, count_right

fruit = read(sys.argv[1])
best = 0
most_right = 0

for cutoff in range(0, 251):
    right = count_right(fruit, cutoff)
    if right > most_right:
        best = cutoff
        most_right = right
        print("cutoff", cutoff, "gets", right, "right")

print("I learned: heavier than", best, "grams is an apple")
print("Right:", most_right, "of", len(fruit))

if len(sys.argv) > 2:
    weight = int(sys.argv[2])
    print("My guess for", weight, "grams:", guess(weight, best))
