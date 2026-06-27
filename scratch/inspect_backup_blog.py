import re

with open("index.html.backup", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*blog[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    html = m.group(1)
    titles = re.findall(r'<h3[^>]*>(.*?)</h3>', html)
    print(f"Total H3 headings in backup: {len(titles)}")
    print(f"Titles: {titles}")
else:
    print("Blog section not found in backup!")
