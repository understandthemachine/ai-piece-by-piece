# Episode 3: Nearest neighbors

How to download these files and open a terminal in this folder: see the [main page](https://github.com/understandthemachine/ai-piece-by-piece#readme).

| File | What it is |
| --- | --- |
| `fruit.py` | Reads the fruit files. The same as in episode 2. |
| `near.py` | Guess a fruit by looking at the ones closest to it. |
| `mistake.txt` | The same fruits, but one apple is named lemon |
| `plums.txt` | 18 fruits: lemons, apples and plums |

## Commands in this episode

```bash
cat near.py
python3 near.py plums.txt 150 5 1
python3 near.py plums.txt 165 6 1
python3 near.py plums.txt 165 6 1 fair
python3 near.py mistake.txt 172 6.7 1 fair
python3 near.py mistake.txt 172 6.7 3 fair
python3 near.py plums.txt 172 6.7 18 fair
python3 near.py plums.txt 5000 8 3 fair
```

On Windows, type `python` instead of `python3`.

The numbers are made up for the lesson. Change them, and see what happens.
