import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Let's find all section tags or elements with class/id that look like sections
# We'll use a regex to find all <section> elements
sections = re.findall(r'<section[^>]*>', content)
print("=== Section Tags in index.html ===")
for idx, s in enumerate(sections):
    print(f"[{idx+1}] {s}")
