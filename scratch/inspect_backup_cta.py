import re

with open("index.html.backup", "r", encoding="utf-8") as f:
    content = f.read()

# Let's search for cta-contact in index.html.backup
# Find all tags with class containing cta-contact
matches = re.finditer(r'<[a-zA-Z0-9\-]+[^>]*class="[^"]*cta-contact[^"]*"[^>]*>', content)
for m in matches:
    print(f"Tag: {m.group(0)}")
    start = m.start()
    end = min(len(content), start + 1000)
    print(content[start:end])
    print()
