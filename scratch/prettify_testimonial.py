import re
import sys
from xml.dom import minidom

sys.stdout.reconfigure(encoding='utf-8')

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'(<section[^>]*class="[^"]*testimonial[^"]*"[^>]*>.*?</section>)', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    
    # Let's clean up tag spacing a bit to help display it nicely
    cleaned = re.sub(r'>\s*<', '>\n<', sect_html)
    lines = cleaned.splitlines()
    
    # Let's print out lines with tags
    for idx, l in enumerate(lines[:100]): # print first 100 lines
        print(f"{idx+1:03d}: {l}")
    if len(lines) > 100:
        print(f"... and {len(lines) - 100} more lines.")
else:
    print("Testimonial not found.")
