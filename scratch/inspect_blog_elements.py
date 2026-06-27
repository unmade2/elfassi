import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*blog[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    html = m.group(1)
    # Find all occurrences of role="listitem" and see their classes, classes, attributes, etc.
    matches = list(re.finditer(r'(<div[^>]*role="listitem"[^>]*>.*?</div>\s*</div>\s*</div>\s*</div>)', html, re.DOTALL))
    print(f"Total listitem matches found: {len(matches)}")
    for i, match in enumerate(matches):
        print(f"\n--- ListItem {i+1} ---")
        item_html = match.group(1)
        # Find classes, data-w-id, aria-hidden, etc.
        tag_match = re.search(r'<div[^>]*role="listitem"[^>]*>', item_html)
        print(f"Tag: {tag_match.group(0) if tag_match else 'unknown'}")
        titles = re.findall(r'<h3[^>]*>(.*?)</h3>', item_html)
        print(f"Titles: {titles}")
else:
    print("Blog section not found!")
