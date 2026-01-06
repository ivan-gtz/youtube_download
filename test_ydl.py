import yt_dlp
import json

def get_video_info(url):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info

if __name__ == "__main__":
    # Test with a popular video
    url = "https://www.youtube.com/watch?v=aqz-KE-bpKQ" # Rickroll for testing
    info = get_video_info(url)
    formats = info.get('formats', [])
    
    print(f"Title: {info.get('title')}")
    print(f"Number of formats: {len(formats)}")
    
    # Save a sample to inspect
    with open('sample_info.json', 'w') as f:
        json.dump(info, f, indent=2)
