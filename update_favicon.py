import os
import re

root_dir = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
icon_file = "699d38176e2a686047a0f652_elfassi.svg"

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            path = os.path.join(root, file)
            # determine relative path to images
            if root == root_dir:
                img_path = f"./images/{icon_file}"
            else:
                img_path = f"../images/{icon_file}"
            
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            
            # replace shortcut icon
            content = re.sub(r'<link[^>]*rel="shortcut icon"[^>]*>', f'<link href="{img_path}" rel="shortcut icon" type="image/svg+xml">', content)
            # replace apple-touch-icon
            content = re.sub(r'<link[^>]*rel="apple-touch-icon"[^>]*>', f'<link href="{img_path}" rel="apple-touch-icon">', content)
            
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
print("Favicons updated in all HTML files.")
