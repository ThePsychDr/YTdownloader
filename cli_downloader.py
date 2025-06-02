import yt_dlp

def download_video(url):
    ydl_opts = {
        'format': 'bv*+ba/best',
        'outtmpl': '%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'ffmpeg_location': 'ffmpeg/ffmpeg.exe',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    url = input("Enter YouTube URL: ")
    download_video(url)
