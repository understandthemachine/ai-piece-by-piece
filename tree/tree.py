# A decision tree: find good yes-or-no questions, one after the other.
import sys
from collections import Counter
from fruit import read

COLUMNS = ["weight", "sweetness"]

def most_common(group):
    return Counter(f[2] for f in group).most_common(1)[0][0]

def mistakes(group):
    """How many are wrong, if the whole group gets one name?"""
    return len(group) - Counter(f[2] for f in group).most_common(1)[0][1]

def mixed(group):
    """0 when all are the same kind; larger when they are mixed."""
    return len(group) - sum(n * n for n in Counter(f[2] for f in group).values()) / len(group)

def best_question(group):
    best = None
    for column in (0, 1):
        values = sorted(set(f[column] for f in group))
        for low, high in zip(values, values[1:]):
            cutoff = (low + high) / 2
            yes = [f for f in group if f[column] < cutoff]
            no = [f for f in group if f[column] >= cutoff]
            score = mixed(yes) + mixed(no)
            if best is None or score < best[0]:
                best = (score, column, cutoff, yes, no)
    return best

def grow(group, levels):
    question = best_question(group)
    if levels == 0 or mixed(group) == 0 or question is None:
        return most_common(group), len(group), mistakes(group)
    score, column, cutoff, yes, no = question
    return column, cutoff, grow(yes, levels - 1), grow(no, levels - 1)

def show(tree, space=""):
    if len(tree) == 3:
        name, count, wrong = tree
        print(f"{space}-> {name}   ({count} fruits, {wrong} wrong)")
    else:
        column, cutoff, yes, no = tree
        print(f"{space}{COLUMNS[column]} below {cutoff:g}?")
        print(f"{space}yes:")
        show(yes, space + "    ")
        print(f"{space}no:")
        show(no, space + "    ")

def guess(tree, f):
    while len(tree) == 4:
        column, cutoff, yes, no = tree
        tree = yes if f[column] < cutoff else no
    return tree[0]

if __name__ == "__main__":
    show(grow(read(sys.argv[1]), int(sys.argv[2])))
