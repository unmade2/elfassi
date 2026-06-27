import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*blog[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    html = m.group(1)
    blog_items = re.findall(r'<div class="blog-item[^>]*>.*?</div>\s*</div>\s*</div>', html, re.DOTALL)
    print(f"Found {len(blog_items)} outer blog-item containers.")
    for i, bi in enumerate(blog_items):
        print(f"\n--- Outer blog-item Container {i+1} ---")
        list_items = re.findall(r'<div role="listitem"[^>]*>.*?</h3>', bi, re.DOTALL)
        print(f"Contains {len(list_items)} role='listitem' headings:")
        for li in list_items:
            t = re.search(r'<h3[^>]*>(.*?)</h3>', li)
            print(f"  - {t.group(1) if t else 'No title'}")
else:
    print("Blog section not found!")
