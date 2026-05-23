# YouTube Converter

Paste a YouTube link, pick mp3 or mp4, done. That's literally it.

Works with single videos and full playlists. Always downloads the best quality. Runs entirely in your terminal — no browser, no sketchy websites, no ads.

## Getting started

Make sure you have Python 3.8 or newer. Then either install deps yourself:

```
pip install -r requirements.txt
```

Or just run it and it'll grab what it needs:

```
python download.py
```

Files land in a `Music` folder right next to the script. If you want them somewhere else:

```
python download.py D:\Songs
```

## How it works

1. You paste a link
2. You pick mp3 or mp4 (arrow keys)
3. It downloads
4. It asks for the next link — keep going or hit `Ctrl+C` to bail

If a file with the same name already exists, it'll ask before downloading again. No wasted bandwidth.

## What links work

Pretty much anything YouTube:

- `youtu.be/...`
- `youtube.com/watch?v=...`
- `youtube.com/playlist?list=...`
- Video links with `&list=` in them (downloads the whole playlist)

## Built with

- [pytubefix](https://github.com/JuanBindez/pytubefix) — does the heavy lifting
- [InquirerPy](https://github.com/kazhala/InquirerPy) — makes the terminal menu look nice
