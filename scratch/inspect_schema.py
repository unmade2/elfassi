import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Find JSON-LD block
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL)
if m:
    print("=== Schema Content ===")
    print(m.group(1).strip()[:1000])
    print("...")
else:
    print("No JSON-LD schema found.")
