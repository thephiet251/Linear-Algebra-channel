# Linear algebra problems, solved in motion

Source code for the channel's videos. Each video works through one problem and shows what every step does.

![A line turning around the solution during Gaussian elimination](docs/bai01.gif)

## Lessons

| Lesson | Topic | Source | YouTube text |
|---|---|---|---|
| 1 | A 2×2 system by Gaussian elimination, then a faster way | [bai01.py](bai01/bai01.py) | [youtube.md](bai01/youtube.md) |
| 2 | A 3×3 system by increasing index, then with a pivot chosen to avoid fractions | [bai02.py](bai02/bai02.py) | [youtube.md](bai02/youtube.md) |

## Rendering

You need Python 3.11 or later, [Manim](https://docs.manim.community/en/stable/installation.html) and LaTeX.

```bash
pip install -r requirements.txt

# Download the English voice (about 350 MB)
G=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
mkdir -p assets/kokoro
curl -L -o assets/kokoro/kokoro-v1.0.onnx $G/kokoro-v1.0.onnx
curl -L -o assets/kokoro/voices-v1.0.bin $G/voices-v1.0.bin

manim -qh --fps 30 bai01/bai01.py Bai01         # video
manim -s -r 1280,720 bai01/bai01.py Bia01       # thumbnail
```

Run the `manim` commands one at a time: two at once in the same folder delete each other's temporary files.

Output goes to `media/`, and subtitles to `media/phu_de/`. Use `-ql` instead of `-qh --fps 30` for a quick preview. Set `CHU=vi` to put Vietnamese text on screen.

## Adding a lesson

Create `baiNN/baiNN.py` with a class that extends `BaiGiai` from [chung/khung.py](chung/khung.py). Animations inside `with self.giang(en, vi, loi)` play along with the narration. `en` and `vi` are the English and Vietnamese subtitles. `loi` is the narration spelled out in words, needed when a line contains symbols: `x₁ = 2` is read "x one equals two".

## Credits

- Voice: [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), voice am_michael, Apache 2.0
- Font: Be Vietnam Pro, [OFL](assets/fonts/OFL.txt)
