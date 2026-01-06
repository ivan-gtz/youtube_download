import os
import yt_dlp
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import json

app = FastAPI()

# Enable CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DOWNLOAD_DIR = os.path.join(os.getcwd(), "downloads")
if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

# API routes will go here

class VideoLink(BaseModel):
    url: str

class DownloadRequest(BaseModel):
    url: str
    video_id: str
    audio_id: Optional[str] = None
    is_audio_only: bool = False

@app.post("/info")
def get_info(link: VideoLink):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(link.url, download=False)
            
            formats = info.get('formats', [])
            
            video_options = []
            audio_options = []
            
            # Seen resolutions to avoid duplicates
            seen_resolutions = set()
            
            for f in formats:
                # Video only formats
                if f.get('vcodec') != 'none' and f.get('acodec') == 'none':
                    res = f.get('height')
                    if res and res not in seen_resolutions:
                        video_options.append({
                            'id': f.get('format_id'),
                            'extension': f.get('ext'),
                            'resolution': f"{res}p",
                            'note': f.get('format_note'),
                            'filesize': f.get('filesize') or f.get('filesize_approx')
                        })
                        seen_resolutions.add(res)
                
                # Audio formats
                elif f.get('vcodec') == 'none' and f.get('acodec') != 'none':
                    lang = f.get('language') or f.get('language_preference') or 'unknown'
                    # Better language detection for multi-audio videos
                    if 'format_note' in f and f['format_note']:
                        note = f['format_note'].lower()
                        if 'dub' in note or '(' in note:
                            lang = f['format_note']

                    audio_options.append({
                        'id': f.get('format_id'),
                        'extension': f.get('ext'),
                        'bitrate': f"{int(f.get('abr') or 0)}kbps",
                        'language': lang,
                        'note': f.get('format_note'),
                        'filesize': f.get('filesize') or f.get('filesize_approx')
                    })

            # Sort video options by resolution (numeric)
            video_options.sort(key=lambda x: int(x['resolution'][:-1]) if x['resolution'][:-1].isdigit() else 0, reverse=True)
            
            return {
                "title": info.get('title'),
                "thumbnail": info.get('thumbnail'),
                "duration": info.get('duration'),
                "author": info.get('uploader'),
                "video_options": video_options,
                "audio_options": audio_options,
                "url": link.url
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/download")
async def start_download(req: DownloadRequest, background_tasks: BackgroundTasks):
    try:
        background_tasks.add_task(download_video, req.url, req.video_id, req.audio_id, req.is_audio_only)
        return {"status": "started", "message": "Downloading in background..."}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

def download_video(url, video_id, audio_id, is_audio_only):
    common_opts = {
        'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
        'retries': 10,
        'fragment_retries': 10,
        'continuedl': True,
        'socket_timeout': 30,
        'nocheckcertificate': True,
        'quiet': False,
        'no_warnings': False,
        'buffersize': 1024 * 16,
        'http_chunk_size': 10485760,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'restrictfilenames': True,  # Avoid issues with Windows file names
    }

    try:
        if is_audio_only:
            ydl_opts = {
                **common_opts,
                'format': video_id + '/bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            }
        else:
            # Combine specific video + specific audio language
            fmt = f"{video_id}+{audio_id}" if audio_id else f"{video_id}+bestaudio"
            ydl_opts = {
                **common_opts,
                'format': fmt,
                'merge_output_format': 'mp4',
            }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"ERROR DURANTE LA DESCARGA: {str(e)}")

# Mount static files (at the end to not shadow API routes)
app.mount("/", StaticFiles(directory=".", html=True), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8010)
