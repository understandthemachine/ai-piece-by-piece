# The laziest program in the world: it never looks at the fruit.
import sys

right = 0
rotten = 0
found = 0

for line in open(sys.argv[1]):
    answer = line.split()[1]
    guess = "fine"
    if guess == answer:
        right = right + 1
    if answer == "rotten":
        rotten = rotten + 1
        if guess == "rotten":
            found = found + 1

print("Right:", right, "of 100")
print("Rotten fruit found:", found, "of", rotten)
