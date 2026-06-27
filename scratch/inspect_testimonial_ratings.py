import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Let's find all clint-review-wrap divs inside testimonial
m = re.search(r'<section[^>]*class="[^"]*testimonial[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    wraps = re.findall(r'(<div class="clint-review-wrap">.*?</div>)', sect_html, re.DOTALL)
    print(f"Found {len(wraps)} clint-review-wrap divs:")
    for idx, w in enumerate(wraps):
        print(f"--- Rating Wrap {idx+1} ---")
        print(w)
        print()
else:
    print("Testimonial not found.")
