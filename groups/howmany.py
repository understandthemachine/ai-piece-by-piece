# How many groups? Try each number, with 20 different starts, and keep the best.
from groups import find_groups, spread

for k in range(1, 9):
    best = min(spread(*find_groups(k, start)) for start in range(20))
    print(k, f"{best:5.1f}", "#" * round(best * 2))
