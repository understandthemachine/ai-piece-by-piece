# A forest: many trees, each grown from a different handful of fruit. They vote.
from collections import Counter
from random import Random
from fruit import read
from tree import grow, guess

fruit = read("orchard.txt")
one = many = 0
for number in range(1, 31):
    chance = Random(number)
    mix = fruit[:]
    chance.shuffle(mix)
    practice, hidden = mix[:60], mix[60:]
    alone = grow(practice, 12)
    trees = [grow(chance.choices(practice, k=60), 12) for t in range(50)]
    for f in hidden:
        votes = Counter(guess(t, f) for t in trees)
        one += guess(alone, f) == f[2]
        many += votes.most_common(1)[0][0] == f[2]
print(f"One big tree:  {one / 30:.1f} of 30")
print(f"Fifty trees:   {many / 30:.1f} of 30")
