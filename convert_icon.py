from PIL import Image
import os

png_path = "icon.png"
ico_path = "icon.ico"

if os.path.exists(png_path):
    img = Image.open(png_path)
    # Resize for a good ico (standard is 256x256 max)
    img.save(ico_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
    print(f"Successfully converted {png_path} to {ico_path}")
else:
    print(f"Error: {png_path} not found")
