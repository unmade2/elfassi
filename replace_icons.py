import os
import glob

base_dir = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
html_files = glob.glob(os.path.join(base_dir, "*.html")) + glob.glob(os.path.join(base_dir, "pages", "*.html"))

replace_map = {
    "699c8bc2cfd9044882d1edd8_black-truffle.svg": "caesar-icon.svg",
    "699c8c8a5c47371e517445df_pan-seared.svg": "moroccan-icon.svg"
}

for filepath in html_files:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        for old, new in replace_map.items():
            content = content.replace(old, new)
            
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Updated {filepath}")
    except Exception as e:
        print(f"Error processing {filepath}: {e}")

print("Done replacing icons.")
