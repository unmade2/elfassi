import os
import re
import json

image_usage = {}

def process_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            # Find all <img ...> tags
            imgs = re.findall(r'<img[^>]+>', content)
            for img in imgs:
                src_match = re.search(r'src=["\']([^"\']+)["\']', img)
                alt_match = re.search(r'alt=["\']([^"\']*)["\']', img)
                if src_match:
                    src = src_match.group(1).split('/')[-1]
                    alt = alt_match.group(1) if alt_match else "No alt text"
                    
                    if src not in image_usage:
                        image_usage[src] = []
                    image_usage[src].append({'file': os.path.basename(filepath), 'alt': alt})
    except Exception as e:
        print(f"Error reading {filepath}: {e}")

# Process html files in current dir
for file in os.listdir('.'):
    if file.endswith('.html'):
        process_file(file)

# Process html files in pages/
if os.path.exists('pages'):
    for file in os.listdir('pages'):
        if file.endswith('.html'):
            process_file(os.path.join('pages', file))

for img, uses in image_usage.items():
    print(f"Image: {img}")
    for use in uses[:2]: # max 2 uses printed to avoid spam
        print(f"  - In {use['file']}, Alt: {use['alt']}")
    if len(uses) > 2:
        print(f"  ... and {len(uses) - 2} more uses")
    print()
