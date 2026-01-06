# YouTube Master Downloader v0.1.0-alpha

A sleek, desktop-ready YouTube downloader built with Python (FastAPI + yt-dlp) and a modern web frontend.

**Estado:** Alfa v0.1.0

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Ensure you have `ffmpeg` installed and in your PATH.

## Running the App

Execute `run_app.bat` or run:
```bash
python main.py
```
Then navigate to `http://127.0.0.1:8000`.

## Features
- Search and analyze video info.
- Choose between multiple video resolutions.
- **Multi-audio track support**: Choose exactly which language to download (ideal for multi-dubbed videos).
- Extract audio only with different bitrates.
- Dark theme with glassmorphism aesthetics.
- Background downloads with connection recovery.
