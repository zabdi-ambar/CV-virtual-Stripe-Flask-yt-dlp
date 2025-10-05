import os
import yt_dlp

os.environ["PATH"] += os.pathsep + "C:\\ffmpeg\\bin"
DOWNLOAD_FOLDER = os.path.join("static", "downloads")
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

def download_video(url: str) -> str:
    ydl_opts = {
        'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s-%(id)s.%(ext)s'),
        'format': 'best',
        'quiet': True,
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4'
        }]
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)

        if not filename.endswith(".mp4"):
            filename = os.path.splitext(filename)[0] + ".mp4"

        if not os.path.exists(filename):
            raise FileNotFoundError(f"Archivo no encontrado: {filename}")

        return os.path.basename(filename)
