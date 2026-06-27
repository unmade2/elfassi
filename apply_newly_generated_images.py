import os
import shutil

base_dir = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
brain_dir = r"C:\Users\unmad\.gemini\antigravity\brain\0d42d482-31c4-4802-88ee-ddd2500ee589"
images_dir = os.path.join(base_dir, "images")

# The specific files generated successfully in this session:
new_images = {
    "kefta-kebab": "kefta_kebab_1782437615852.png",
    "fish-pastilla": "fish_pastilla_1782437629177.png",
    "chicken-pastilla": "chicken_pastilla_1782437646168.png",
    "fruit-salad": "fruit_salad_1782437658523.png"
}

# 1. Copy images
for slug, filename in new_images.items():
    src = os.path.join(brain_dir, filename)
    dst = os.path.join(images_dir, f"{slug}.png")
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"Copied {src} to {dst}")
    else:
        print(f"File not found: {src}")

# 2. Run fix_all.py to apply updates and regenerate pages/menu
import subprocess
try:
    print("Running fix_all.py...")
    result = subprocess.run(["python", "fix_all.py"], cwd=base_dir, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("Errors:")
        print(result.stderr)
except Exception as e:
    print(f"Failed to run fix_all.py: {e}")
