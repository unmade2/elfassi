import re

with open("index.html.backup", "r", encoding="utf-8") as f:
    content = f.read()

# Find all section tags
sections = re.findall(r'<section[^>]*>', content)
print("=== Sections in index.html.backup ===")
for idx, s in enumerate(sections):
    print(f"[{idx+1}] {s}")
