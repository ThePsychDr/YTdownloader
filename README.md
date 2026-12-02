# YTdownloader

Small Python CLI and Tkinter GUI wrapper around `yt-dlp` for downloading YouTube video (`mp4`) or audio (`mp3`) with selectable quality presets.

## Requirements

- Python 3.7+
- `yt-dlp` (`pip install yt-dlp`)
- [FFmpeg](https://www.gyan.dev/ffmpeg/builds/) — place the real `ffmpeg.exe` inside `ffmpeg/` (replacing the placeholder) or have `ffmpeg` on `PATH`

## Usage

### CLI

Downloads the best video + audio merged to `.mp4` in the current folder:

```bash
python cli_downloader.py
```

### GUI

Lets you fetch available resolutions for a URL, pick `mp4` or `mp3`, choose a quality (`best`, `1080`, `720`, `480`, `360`), and pick an output folder:

```bash
python gui_downloader.py
```

## Build Windows `.exe`

```bat
pip install pyinstaller
build.bat
```
