# The program from episode 1, but we choose which number it looks at.
import sys
from fruit import read

fruit = read(sys.argv[1])
column = ["weight", "sweetness"].index(sys.argv[2])
best = 0
most_right = 0

for cutoff in sorted(f[column] for f in fruit):
    right = 0
    for f in fruit:
        guess = "apple" if f[column] > cutoff else "lemon"
        if guess == f[2]:
            right = right + 1
    if right > most_right:
        best = cutoff
        most_right = right

print("I learned: if", sys.argv[2], "is more than", best, "say apple")
print("Right:", most_right, "of", len(fruit))
