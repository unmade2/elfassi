import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Let's find all sections
sections = re.findall(r'(<section[^>]*>.*?</section>)', content, re.DOTALL)

for i, sect in enumerate(sections):
    tag_match = re.match(r'<section[^>]*class="([^"]*)"[^>]*>', sect)
    sect_classes = tag_match.group(1) if tag_match else "unknown"
    
    transforms = re.findall(r'style="[^"]*(?:transform|translate)[^"]*"', sect)
    print(f"Section {i+1} ({sect_classes}): {len(transforms)} inline transforms")
    for j, t in enumerate(transforms[:5]):
        print(f"  [{j+1}] {t[:100]}...")
