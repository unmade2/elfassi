import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'(<section[^>]*class="[^"]*testimonial[^"]*"[^>]*>.*?</section>)', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    cleaned = re.sub(r'>\s*<', '>\n<', sect_html)
    lines = cleaned.splitlines()
    for idx, l in enumerate(lines[100:]):
        print(f"{idx+101:03d}: {l}")
else:
    print("Testimonial not found.")
