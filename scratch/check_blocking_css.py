import re

with open("styles/elfassi.webflow.shared.079726abe.css", "r", encoding="utf-8") as f:
    css = f.read()

# Find rules matching w-mod-js and containing hidden or opacity
matches = []
# Let's search for lines containing w-mod-js
for line in css.splitlines():
    if "w-mod-js" in line and ("hidden" in line or "opacity" in line or "display: none" in line):
        matches.append(line)

print(f"Found {len(matches)} potential blocking rules in main CSS file:")
for m in matches[:30]:
    print(m)
