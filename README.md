# YouTube Master Downloader v0.1.0-alpha

A sleek, desktop-ready YouTube downloader built with Python (FastAPI + yt-dlp) and a modern web frontend.

**Estado:** Alfa v0.1.0

## Installation & Running the App

### For Windows
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Ensure you have `ffmpeg` installed and in your PATH.
3. Execute `run_app.bat` to start the server and open the UI automatically.

### For macOS
1. **Install system dependencies (FFmpeg):**
   Open your terminal and install FFmpeg using Homebrew:
   ```bash
   brew install ffmpeg
   ```
2. **Create and activate a virtual environment (Recommended):**
   In your terminal, navigate to the project folder and run:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install Python dependencies:**
   With the virtual environment activated, install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. **Start the application:**
   Run the server using the following command:
   ```bash
   python3 main.py
   ```
5. **Open the interface:**
   Open your web browser and navigate to `http://127.0.0.1:8010`

## Features
- Search and analyze video info.
- Choose between multiple video resolutions.
- **Multi-audio track support**: Choose exactly which language to download (ideal for multi-dubbed videos).
- Extract audio only with different bitrates.
- Dark theme with glassmorphism aesthetics.
- Background downloads with connection recovery.
