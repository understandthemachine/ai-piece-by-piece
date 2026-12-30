# AI, Piece by Piece

The programs and data from the YouTube series "AI, Piece by Piece", on the channel [Understand the Machine](https://www.youtube.com/channel/UC5TFdpHekCpLAHh_NpU0bPg). They are short, written in plain Python, and need no extra packages.

| Episode | Title | Folder |
| --- | --- | --- |
| 1 | What is AI, really? | `rule` |
| 2 | Data is just numbers | `numbers` |
| 3 | Nearest neighbors | `neighbors` |
| 4 | Is it any good? | `good` |
| 5 | Finding groups without names | `groups` |
| 6 | Decision trees | `tree` |
| 7 | Fitting a line | `line` |
| 8 | Gradient descent | `line` |
| 9 | One neuron | `neuron` |
| 10 | A small neural network | `network` |
| 11 | Reading numbers | `network` |
| 12 | From here to ChatGPT | `words` |

Each folder is added when its episode comes out.

## Get the files

You need Python 3.12 or newer.

### Windows

1. If you don't have Python yet, install it from [python.org](https://www.python.org/downloads/).
2. On the [main page](https://github.com/understandthemachine/ai-piece-by-piece), click the green **Code** button, then **Download ZIP**.
3. Right-click the ZIP file, choose **Extract All**, and open the folder of your episode, for example `rule`.
4. Right-click an empty spot in that folder and choose **Open in Terminal**.
5. Type `python` where the video says `python3`:

```powershell
python learn.py farm1.txt
```

### Linux

These commands put everything in a folder called `ai` in your home folder, as in the videos. Run them again to get new episodes. Files you changed under their old names are replaced.

```bash
mkdir -p ~/ai
wget -O ~/ai.tar.gz https://github.com/understandthemachine/ai-piece-by-piece/archive/refs/heads/main.tar.gz
tar -xf ~/ai.tar.gz -C ~/ai --strip-components=1
cd ~/ai/rule
python3 learn.py farm1.txt
```

### macOS

The same, but download with `curl` instead of `wget`:

```bash
curl -L -o ~/ai.tar.gz https://github.com/understandthemachine/ai-piece-by-piece/archive/refs/heads/main.tar.gz
```

## If something goes wrong

- **`No such file or directory`**: the terminal is in the wrong folder. The programs look for their data in the folder you are in.
- **`python` opens the Microsoft Store, or isn't found**: Python isn't installed yet. Install it, then open a new terminal.

## License

You may use, change and share these files under the MIT License: see `LICENSE`.
