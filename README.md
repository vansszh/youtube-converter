# YouTube Converter

A dead simple terminal tool to download YouTube videos or playlists as mp3/mp4 in the best quality available. No GUI, no bloat, just paste and go.

## What it does

- Downloads single videos or entire playlists
- Lets you pick between mp3 (audio) and mp4 (video)
- Always grabs the highest quality available
- Skips files that already exist (asks before re-downloading)
- Loops so you can keep pasting links until you're done

## Setup

You need Python 3.8+ installed. That's it.

```
pip install -r requirements.txt
```

Or just run the script directly — it installs what it needs on first run.

## Usage

```
python download.py
```

Downloads go into a `Music` folder next to the script.

Want a different folder? Pass it as an argument:

```
python download.py Downloads
```

Then just paste a YouTube link, pick your format, and let it rip. Press `Ctrl+C` when you're done.

## Works with

- Single video links (`youtu.be/...` or `youtube.com/watch?v=...`)
- Playlist links (`youtube.com/playlist?list=...`)
- Video links that are part of a playlist (`&list=` in the URL)

## Dependencies

- [pytubefix](https://github.com/JuanBindez/pytubefix) — handles the actual downloading
- [InquirerPy](https://github.com/kazhala/InquirerPy) — the interactive menu in terminal
