import re

with open("index.html.backup", "r", encoding="utf-8") as f:
    content = f.read()

styles = re.findall(r'<style[^>]*>(.*?)</style>', content, re.DOTALL)
print(f"Total style tags in backup: {len(styles)}")
for idx, s in enumerate(styles):
    print(f"\n=== BACKUP Style Tag {idx+1} (Length: {len(s)} chars) ===")
    print(s.strip()[:300])
    if len(s) > 300:
        print("...")
