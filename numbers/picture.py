# Shows a file full of numbers as a picture.
import sys

SHADES = " .:-=+*#%@"      # 0 is dark, 9 is bright

for line in open(sys.argv[1]):
    row = ""
    for number in line.split():
        n = int(number)
        if "negative" in sys.argv:
            n = 9 - n
        row = row + SHADES[n] * 2
    print(row)
