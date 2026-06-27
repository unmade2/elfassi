import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*testimonial[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    
    # Split into lines and search for clint-review-wrap
    lines = sect_html.split('\n')
    for idx, line in enumerate(lines):
        if "clint-review-wrap" in line or "testimonial-item-box" in line or "testimonial-row" in line:
            # print surrounding lines
            start = max(0, idx - 2)
            end = min(len(lines), idx + 5)
            print(f"--- Line {idx+1} ---")
            for j in range(start, end):
                print(f"{j+1}: {lines[j].strip()[:150]}")
            print()
else:
    print("Testimonial not found.")
