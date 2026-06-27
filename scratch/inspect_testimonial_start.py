import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*testimonial[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    print(m.group(1)[:3000])
else:
    print("Testimonial section not found!")
