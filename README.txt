YouTube Downloader - CLI and GUI Versions (With Quality Options)
----------------------------------------------------------------

1. Requirements:
   - Python 3.7+
   - yt-dlp: pip install yt-dlp
   - ffmpeg.exe (place in ffmpeg folder, replace placeholder)

2. CLI Usage:
   - Run cli_downloader.py
   - Enter YouTube URL

3. GUI Usage:
   - Run gui_downloader.py
   - Paste URL, select format (mp4/mp3), quality (best, 1080p, 720p, etc.), and output folder
   - Click Download

4. Build as .EXE:
   - Install pyinstaller: pip install pyinstaller
   - Run build.bat

NOTE: Replace the dummy ffmpeg.exe with the real one from:
https://www.gyan.dev/ffmpeg/builds/
