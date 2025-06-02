@echo off
REM Build CLI version
pyinstaller --onefile --add-binary "ffmpeg/ffmpeg.exe;ffmpeg" cli_downloader.py

REM Build GUI version
pyinstaller --onefile --add-binary "ffmpeg/ffmpeg.exe;ffmpeg" gui_downloader.py
pause
