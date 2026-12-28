# Episode 2: Data is just numbers

How to download these files and open a terminal in this folder: see the [main page](https://github.com/understandthemachine/ai-piece-by-piece#readme).

| File | What it is |
| --- | --- |
| `fruit.py` | Shared by learn.py and map.py. |
| `learn.py` | The program from episode 1, but we choose which number it looks at. |
| `letters.py` | Shows the number behind every letter. |
| `map.py` | Every fruit becomes a spot: weight goes across, sweetness goes up. |
| `picture.py` | Shows a file full of numbers as a picture. |
| `cat.txt` | A picture of a cat, as numbers |
| `farm3.txt` | The third farm: 12 fruits |
| `plums.txt` | 18 fruits: lemons, apples and plums |

## Commands in this episode

```bash
cat farm3.txt
python3 learn.py farm3.txt weight
python3 learn.py farm3.txt sweetness
python3 map.py farm3.txt
python3 map.py plums.txt 150 5
cat cat.txt
python3 picture.py cat.txt
python3 picture.py cat.txt negative
python3 letters.py cat
python3 letters.py Cat
```

On Windows, type `python` instead of `python3`.

The numbers are made up for the lesson. Change them, and see what happens.
