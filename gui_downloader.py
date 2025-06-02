import yt_dlp
import tkinter as tk
from tkinter import filedialog, messagebox
import os

def get_ffmpeg_path():
    bundled = os.path.join("ffmpeg", "ffmpeg.exe")
    return bundled if os.path.isfile(bundled) else None

def fetch_qualities():
    url = url_entry.get()
    if not url:
        messagebox.showerror("Missing URL", "Please enter a YouTube URL first.")
        return

    try:
        with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
            info = ydl.extract_info(url, download=False)
            formats = info.get("formats", [])
            resolutions = sorted(
                {f.get("height") for f in formats if f.get("vcodec") != "none" and f.get("height")},
                reverse=True
            )
            menu = quality_menu["menu"]
            menu.delete(0, "end")
            menu.add_command(label="best", command=tk._setit(quality_var, "best"))
            for res in resolutions:
                menu.add_command(label=str(res), command=tk._setit(quality_var, str(res)))
            quality_var.set("best")
    except Exception as e:
        messagebox.showerror("Error", f"Could not fetch formats:\n{e}")

def download():
    url = url_entry.get()
    fmt = format_var.get()
    out_dir = folder_var.get()
    height = quality_var.get()

    if not url or not out_dir:
        messagebox.showerror("Missing Info", "Please provide a URL and output folder.")
        return

    if fmt == 'mp4':
        fmt_string = "bv*+ba/best" if height == "best" else f"bestvideo[height<={height}]+bestaudio/best"
    else:
        fmt_string = "bestaudio/best"

    ffmpeg_path = get_ffmpeg_path()
    options = {
        'format': fmt_string,
        'outtmpl': f'{out_dir}/%(title)s.%(ext)s',
        'merge_output_format': fmt,
        'quiet': False
    }

    if ffmpeg_path:
        options['ffmpeg_location'] = ffmpeg_path

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([url])
        messagebox.showinfo("Done", f"{fmt.upper()} download complete.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def browse_folder():
    path = filedialog.askdirectory()
    if path:
        folder_var.set(path)

root = tk.Tk()
root.title("YouTube Downloader")

tk.Label(root, text="YouTube URL:").grid(row=0, column=0, sticky="e")
url_entry = tk.Entry(root, width=50)
url_entry.grid(row=0, column=1, padx=5, pady=5)
tk.Button(root, text="Fetch Qualities", command=fetch_qualities).grid(row=0, column=2, padx=5)

tk.Label(root, text="Format:").grid(row=1, column=0, sticky="e")
format_var = tk.StringVar(value="mp4")
tk.OptionMenu(root, format_var, "mp4", "mp3").grid(row=1, column=1, sticky="w", padx=5)

tk.Label(root, text="Quality:").grid(row=2, column=0, sticky="e")
quality_var = tk.StringVar(value="best")
quality_menu = tk.OptionMenu(root, quality_var, "best", "1080", "720", "480", "360")
quality_menu.grid(row=2, column=1, sticky="w", padx=5)

tk.Label(root, text="Output Folder:").grid(row=3, column=0, sticky="e")
folder_var = tk.StringVar()
tk.Entry(root, textvariable=folder_var, width=38).grid(row=3, column=1, sticky="w", padx=5)
tk.Button(root, text="Browse", command=browse_folder).grid(row=3, column=1, sticky="e", padx=5)

tk.Button(root, text="Download", command=download).grid(row=4, column=0, columnspan=3, pady=10)

root.mainloop()
