import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'(<section[^>]*class="[^"]*blog[^"]*"[^>]*>.*?</section>)', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    cleaned = re.sub(r'>\s*<', '>\n<', sect_html)
    lines = cleaned.splitlines()
    for idx, l in enumerate(lines[:150]):
        print(f"{idx+1:03d}: {l}")
    if len(lines) > 150:
        print(f"... and {len(lines) - 150} more lines.")
else:
    print("Blog section not found.")
