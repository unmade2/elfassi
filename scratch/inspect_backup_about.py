import re

with open("index.html.backup", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*about[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    # Print the first 2000 characters of the about section in the backup
    print("=== BACKUP About Section HTML ===")
    print(sect_html[:2000])
else:
    print("About section not found in backup.")
