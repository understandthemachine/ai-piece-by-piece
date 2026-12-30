# Episode 5: Finding groups without names

How to download these files and open a terminal in this folder: see the [main page](https://github.com/understandthemachine/ai-piece-by-piece#readme).

| File | What it is |
| --- | --- |
| `check.py` | Only now do we look at the real names. |
| `groups.py` | K-Means: find groups in a list of fruit that has no names. |
| `howmany.py` | How many groups? Try each number, with 20 different starts, and keep the best. |
| `fruit.txt` | 90 fruits, with weight and sweetness, but no names |
| `names.txt` | The names of those 90 fruits, kept apart |

## Commands in this episode

```bash
head -4 fruit.txt
cat groups.py
python3 groups.py 3 4
python3 check.py 3 4
python3 groups.py 3 0
python3 check.py 3 0
python3 howmany.py
python3 check.py 2 1
```

On Windows, type `python` instead of `python3`. `head` and `tail` only work on Linux and macOS. On Windows, open the file in Notepad to read it, and run a program without the part after `|`.

The numbers are made up for the lesson. Change them, and see what happens.
