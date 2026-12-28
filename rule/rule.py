# A person chose this number.
import sys
from fruit import read, count_right

cutoff = 125

fruit = read(sys.argv[1])
print("My rule: heavier than", cutoff, "grams is an apple")
print("Right:", count_right(fruit, cutoff), "of", len(fruit))
