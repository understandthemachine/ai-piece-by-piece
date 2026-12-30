# Reads the fruit files. The same as in episode 2.

def read(filename):
    """Read lines such as '95 1.0 lemon' into a list."""
    fruit = []
    for line in open(filename):
        weight, sweetness, name = line.split()
        fruit.append((int(weight), float(sweetness), name))
    return fruit
