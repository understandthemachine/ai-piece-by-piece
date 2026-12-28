# Shows the number behind every letter.
import sys

for letter in sys.argv[1]:
    print(letter, ord(letter))
