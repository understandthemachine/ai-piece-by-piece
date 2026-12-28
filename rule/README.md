# Episode 1: What is AI, really?

How to download these files and open a terminal in this folder: see the [main page](https://github.com/understandthemachine/ai-piece-by-piece#readme).

| File | What it is |
| --- | --- |
| `fruit.py` | Shared by rule.py and learn.py. |
| `learn.py` | The program finds the number by itself. |
| `rule.py` | A person chose this number. |
| `farm1.txt` | The first farm: 12 fruits, with weight and name |
| `farm2.txt` | The second farm: 12 fruits |
| `farm3.txt` | The third farm: 12 fruits |

## Commands in this episode

```bash
cat farm1.txt
python3 rule.py farm1.txt
cat learn.py
python3 learn.py farm1.txt
cat farm2.txt
python3 rule.py farm2.txt
python3 learn.py farm2.txt
python3 learn.py farm1.txt 155
python3 learn.py farm1.txt 5000
cat farm3.txt
python3 learn.py farm3.txt
```

On Windows, type `python` instead of `python3`.

The numbers are made up for the lesson. Change them, and see what happens.
