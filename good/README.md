# Episode 4: Is it any good?

How to download these files and open a terminal in this folder: see the [main page](https://github.com/understandthemachine/ai-piece-by-piece#readme).

| File | What it is |
| --- | --- |
| `average.py` | One exam can be lucky. So hold 200 exams, each with a different mix. |
| `exam.py` | Hide some of the fruit, learn from the rest, then ask about both. |
| `fruit.py` | Reads the fruit files. The same as in episode 2. |
| `lazy.py` | The laziest program in the world: it never looks at the fruit. |
| `near.py` | Nearest neighbors from episode 3, as a part that other programs can use. |
| `orchard.txt` | 90 fruits, with weight, sweetness and name |
| `rotten.txt` | 100 fruits: 95 fine, 5 rotten |

## Commands in this episode

```bash
cat exam.py
python3 exam.py orchard.txt 1
python3 exam.py orchard.txt 1 mixed 4
python3 exam.py orchard.txt 1,3,5,9,15,25,45,59 mixed 4
python3 exam.py orchard.txt 5 mixed 2
python3 exam.py orchard.txt 5 mixed 10
python3 average.py orchard.txt 1,5,15,45
python3 lazy.py rotten.txt
cat lazy.py
```

On Windows, type `python` instead of `python3`.

The numbers are made up for the lesson. Change them, and see what happens.
