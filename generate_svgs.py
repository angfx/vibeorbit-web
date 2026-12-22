import os

print("=== VibeOrbit AI Prompt to SVG Generator ===")

# Master Style Definition
STYLE_DEFAULTS = {
    "width": 1080,
    "height": 1920,
    "bg": "#F8F9F9",
    "primary": "#5DADE2",
    "accent": "#F1C40F",
    "dark": "#2C3E50"
}

def create_scene_svg(project_name, scene_num, title_text, svg_filename):
    proj_dir = f"/sdcard/Documents/ShadowOffice/Konten/{project_name}/assets_svg"
    os.makedirs(proj_dir, exist_ok=True)
    
    svg_content = f"""<svg width="{STYLE_DEFAULTS['width']}" height="{STYLE_DEFAULTS['height']}" xmlns="http://www.w3.org/2000/svg">
  <!-- Background -->
  <rect width="1080" height="1920" fill="{STYLE_DEFAULTS['bg']}"/>
  
  <!-- Decorative Header Elements (2D Flat Vector Style) -->
  <rect x="80" y="80" width="920" height="120" rx="20" fill="{STYLE_DEFAULTS['primary']}" opacity="0.15"/>
  <text x="540" y="150" font-size="40" font-family="Arial, sans-serif" font-weight="bold" fill="{STYLE_DEFAULTS['dark']}" text-anchor="middle">VIBEORBIT.ID — SCENE {scene_num}</text>
  
  <!-- Central Character / Illustration Placeholder Box -->
  <rect x="140" y="300" width="800" height="900" rx="30" fill="#FFFFFF" stroke="{STYLE_DEFAULTS['primary']}" stroke-width="6"/>
  <circle cx="540" cy="650" r="180" fill="{STYLE_DEFAULTS['primary']}"/>
  <rect x="360" y="860" width="360" height="260" rx="40" fill="{STYLE_DEFAULTS['accent']}"/>
  
  <!-- Text Caption Area -->
  <rect x="100" y="1350" width="880" height="350" rx="25" fill="{STYLE_DEFAULTS['dark']}"/>
  <text x="540" y="1450" font-size="45" font-family="Arial, sans-serif" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{title_text}</text>
  <text x="540" y="1550" font-size="32" font-family="Arial, sans-serif" fill="{STYLE_DEFAULTS['primary']}" text-anchor="middle">Style: 2D Flat Vector | 25yo Male, Light Blue Shirt</text>
  
  <!-- Footer Branding -->
  <text x="540" y="1820" font-size="28" font-family="Arial, sans-serif" fill="#95A5A6" text-anchor="middle">Generated via Shadow Office AI Pipeline</text>
</svg>"""

    file_path = os.path.join(proj_dir, svg_filename)
    with open(file_path, "w") as f:
        f.write(svg_content)
    print(f"Generated SVG: {file_path}")

# Automatically generate SVGs for all scenes in VibeOrbit_Explainer_Effort
scenes_data = [
    (1, "Kerja Keras Tapi Hasil Nihil?", "scene_01.svg"),
    (2, "Effort Justification: Proses Capek ≠ Hasil Bagus", "scene_02.svg"),
    (3, "Fokus ke Sistem, Bukan Rasa Capek", "scene_03.svg"),
    (4, "Berhenti Sibuk, Mulai Cerdas", "scene_04.svg"),
    (5, "Save & Follow @vibeorbit.id", "scene_05.svg")
]

for num, title, filename in scenes_data:
    create_scene_svg("VibeOrbit_Explainer_Effort", num, title, filename)

print("All prompt-based SVG scenes generated successfully.")
