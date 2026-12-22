import os
import subprocess

print("=== VibeOrbit Python Pure Render Pipeline (SVG to MP4 via OpenCV/Pillow) ===")

base_dir = "/sdcard/Documents/ShadowOffice/Konten"
projects = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d))]

for project in projects:
    proj_path = os.path.join(base_dir, project)
    svg_dir = os.path.join(proj_path, "assets_svg")
    out_dir = os.path.join(proj_path, "output_mp4")
    
    os.makedirs(svg_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    
    print(f"Project {project}: Ready for asset compilation.")

print("Pure Python fallback pipeline configured successfully.")
