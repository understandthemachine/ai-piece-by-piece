# Shared by rule.py and learn.py.

def read(filename):
    """Read lines such as '95 lemon' into a list."""
    fruit = []
    for line in open(filename):
        weight, name = line.split()
        fruit.append((int(weight), name))
    return fruit


def guess(weight, cutoff):
    if weight > cutoff:
        return "apple"
    else:
        return "lemon"


def count_right(fruit, cutoff):
    """How many fruits does this cutoff get right?"""
    right = 0
    for weight, name in fruit:
        if guess(weight, cutoff) == name:
            right = right + 1
    return right
