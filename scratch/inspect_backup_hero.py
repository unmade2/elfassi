import re

with open("index.html.backup", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*hero[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    print("=== BACKUP Hero Section HTML ===")
    print(sect_html[:2000])
else:
    print("Hero section not found in backup.")
