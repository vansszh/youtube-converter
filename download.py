import subprocess
import sys
import os

deps = ["pytubefix", "InquirerPy"]
for dep in deps:
    try:
        __import__(dep.lower().replace("-", "_"))
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", dep])

from pytubefix import YouTube, Playlist
from InquirerPy import inquirer

script_dir = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(script_dir, sys.argv[1] if len(sys.argv) > 1 else "Music")
os.makedirs(out_dir, exist_ok=True)


def download_video(yt, choice, dest):
    title = yt.title
    ext = choice
    target = os.path.join(dest, f"{title}.{ext}")

    if os.path.exists(target):
        overwrite = inquirer.confirm(
            message=f"'{title}.{ext}' already exists. Download again?",
            default=False,
        ).execute()
        if not overwrite:
            print("  Skipped.\n")
            return

    if choice == "mp4":
        stream = yt.streams.get_highest_resolution()
        print(f"  Quality: {stream.resolution}")
        stream.download(output_path=dest)
    else:
        stream = yt.streams.get_audio_only()
        downloaded = stream.download(output_path=dest)
        base, _ = os.path.splitext(downloaded)
        mp3_path = base + ".mp3"
        if os.path.exists(mp3_path):
            os.remove(mp3_path)
        os.rename(downloaded, mp3_path)

    print(f"  ✓ {title}\n")


def is_playlist(url):
    return "playlist" in url or "&list=" in url


print("Press Ctrl+C to exit.\n")

while True:
    url = input("Paste YouTube link: ").strip()

    choice = inquirer.select(
        message="Select format:",
        choices=["mp3", "mp4"],
    ).execute()

    if is_playlist(url):
        pl = Playlist(url)
        print(f"\nPlaylist: {pl.title} ({len(pl.video_urls)} videos)")
        print(f"Downloading all as {choice}...\n")
        for i, video in enumerate(pl.videos, 1):
            print(f"[{i}/{len(pl.video_urls)}] {video.title}")
            try:
                download_video(video, choice, out_dir)
            except Exception as e:
                print(f"  ✗ Failed: {e}\n")
        print(f"✓ Playlist done. Saved to: {out_dir}\n")
    else:
        yt = YouTube(url)
        print(f"\nDownloading: {yt.title}\n")
        try:
            download_video(yt, choice, out_dir)
        except Exception as e:
            print(f"✗ Failed: {e}\n")
        print(f"✓ Saved to: {out_dir}\n")
