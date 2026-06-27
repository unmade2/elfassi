import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

styles = re.findall(r'<style[^>]*>(.*?)</style>', content, re.DOTALL)
print("=== Fourth Style Tag content ===")
if len(styles) >= 4:
    print(styles[3])
else:
    print(f"Only found {len(styles)} style tags.")
