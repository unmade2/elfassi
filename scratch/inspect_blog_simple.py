import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*blog[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    html = m.group(1)
    # Find all h3 tags and print 200 characters before and after them
    h3_matches = list(re.finditer(r'<h3[^>]*>(.*?)</h3>', html))
    print(f"Total H3 headings in blog: {len(h3_matches)}")
    for i, match in enumerate(h3_matches):
        start = max(0, match.start() - 150)
        end = min(len(html), match.end() + 150)
        print(f"\n--- Heading {i+1}: {match.group(1)} ---")
        print(html[start:end].replace('\n', ' '))
else:
    print("Blog section not found!")
