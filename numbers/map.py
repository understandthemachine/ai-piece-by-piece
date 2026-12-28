# Every fruit becomes a spot: weight goes across, sweetness goes up.
import sys
from fruit import read

spots = {}

def put(weight, sweetness, letter):
    across = round(weight / 4)
    up = round(sweetness * 2)
    spots[across, up] = letter

for weight, sweetness, name in read(sys.argv[1]):
    put(weight, sweetness, name[0].upper())

if len(sys.argv) > 3:
    put(float(sys.argv[2]), float(sys.argv[3]), "?")

print("sweetness")
for up in range(17, -1, -1):
    side = str(up // 2) if up % 2 == 0 else " "
    print(side, "|", "".join(spots.get((x, up), " ") for x in range(54)))
print("  +" + "-" * 55)
print("    0          50           100          150          200")
print("                                         weight in grams")
