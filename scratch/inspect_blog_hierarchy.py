import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*blog[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    html = m.group(1)
    # Find all blog-collection-list-wrapper elements
    wrappers = re.findall(r'(<div class="blog-collection-list-wrapper w-dyn-list">.*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
    print(f"Found {len(wrappers)} blog-collection-list-wrapper wrappers.")
    for i, wrap in enumerate(wrappers):
        print(f"\n--- Wrapper {i+1} ---")
        items = re.findall(r'<div role="listitem"[^>]*>.*?</h3>', wrap, re.DOTALL)
        print(f"Contains {len(items)} role='listitem' headings:")
        for li in items:
            t = re.search(r'<h3[^>]*>(.*?)</h3>', li)
            tag = re.search(r'<div[^>]*role="listitem"[^>]*>', li)
            print(f"  - Tag: {tag.group(0) if tag else 'unknown'} | Title: {t.group(1) if t else 'No title'}")
else:
    print("Blog section not found!")
