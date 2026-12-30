# Episode 6: Decision trees

How to download these files and open a terminal in this folder: see the [main page](https://github.com/understandthemachine/ai-piece-by-piece#readme).

| File | What it is |
| --- | --- |
| `exam.py` | How many questions in a row are best? The fair exam from episode 4. |
| `forest.py` | A forest: many trees, each grown from a different handful of fruit. They vote. |
| `fruit.py` | Reads the fruit files. The same as in episode 2. |
| `tree.py` | A decision tree: find good yes-or-no questions, one after the other. |
| `orchard.txt` | 90 fruits, with weight, sweetness and name |
| `plums.txt` | 18 fruits: lemons, apples and plums |

## Commands in this episode

```bash
python3 tree.py plums.txt 1
python3 tree.py plums.txt 2
head -40 tree.py | tail -23
python3 tree.py orchard.txt 2
python3 tree.py orchard.txt 12 | tail -40
python3 exam.py
python3 forest.py
```

On Windows, type `python` instead of `python3`. `head` and `tail` only work on Linux and macOS. On Windows, open the file in Notepad to read it, and run a program without the part after `|`.

The numbers are made up for the lesson. Change them, and see what happens.
