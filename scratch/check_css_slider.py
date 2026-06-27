with open("styles/elfassi.webflow.shared.079726abe.css", "r", encoding="utf-8") as f:
    css = f.read()

# Search for classes relating to slider or blog-item left visibility
import re

print("=== CSS Rules for .slider ===")
matches = re.finditer(r'\.slider\b[^{]*\{[^}]*\}', css)
for m in matches:
    print(m.group(0))

print("\n=== CSS Rules for .blog-item ===")
matches = re.finditer(r'\.blog-item[^{]*\{[^}]*\}', css)
for m in matches:
    print(m.group(0))

print("\n=== CSS Rules for mobile/desktop media queries relating to slider ===")
# Let's find media queries and see if slider is hidden or shown
media_blocks = re.findall(r'@media[^{]*\{[^}]*\}', css)
for mb in media_blocks:
    if "slider" in mb or "blog-item" in mb:
        print(mb)
