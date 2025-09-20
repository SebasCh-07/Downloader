import yt_dlp as youtube_dl
import os

siDescargo = False

def descargar_video(url):
    downloads_path = os.path.join(os.path.expanduser('~'), 'Downloads')

    ydl_opts ={
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': os.path.join(downloads_path, '%(title)s.%(ext)s'),
        'merge_output_format': 'mp4',
        'ffmpeg_location': os.path.join(os.getcwd(), 'Downloader_video/ffmpeg-7.1-essentials_build/bin/ffmpeg.exe') 
    } 
    #You have requested merging of multiple formats but ffmpeg is not installed. Aborting due to --abort-on-error, sale este error, REVISAR,
    #posible solución, reinstalar ffmpeg
    try:
        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
            siDescargo = True
    except:
        siDescargo = False
    
    return siDescargo

