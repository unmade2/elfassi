import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Let's search for style attributes containing absolute, fixed, or relative
styles = re.findall(r'<[a-zA-Z0-9\-]+[^>]*style="([^"]*)"[^>]*>', content)
print("=== Inline Styles containing positions ===")
count = 0
for idx, sty in enumerate(styles):
    if "position:" in sty:
        count += 1
        print(f"[{count}] {sty}")
