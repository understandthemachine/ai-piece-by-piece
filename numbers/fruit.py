# Shared by learn.py and map.py.

def read(filename):
    """Read lines such as '95 1.0 lemon' into a list."""
    fruit = []
    for line in open(filename):
        weight, sweetness, name = line.split()
        fruit.append((int(weight), float(sweetness), name))
    return fruit
