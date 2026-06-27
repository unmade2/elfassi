import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

style_tags = re.findall(r'<style[^>]*>(.*?)</style>', content, re.DOTALL | re.IGNORECASE)

print(f"Found {len(style_tags)} style tags in index.html.")
for i, tag in enumerate(style_tags):
    print(f"\n--- STYLE TAG {i+1} ({len(tag)} chars) ---")
    lines = tag.strip().split('\n')
    # Print first 15 lines and last 15 lines if it's very long
    if len(lines) > 40:
        print('\n'.join(lines[:20]))
        print("...")
        print('\n'.join(lines[-20:]))
    else:
        print('\n'.join(lines))
