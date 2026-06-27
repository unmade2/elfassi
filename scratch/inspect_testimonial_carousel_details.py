import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*testimonial[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    
    # We want to extract each slide and print the reviewer name and text
    slides = re.findall(r'<div class="w-slide"[^>]*>(.*?)</div></div>\s*</div>', sect_html, re.DOTALL)
    if not slides:
        # fallback regex
        slides = re.findall(r'<div class="w-slide"[^>]*>(.*?)</div>\s*(?=<div class="w-slide"|<div class="left-arrow"|</div>)', sect_html, re.DOTALL)
    
    print(f"Found {len(slides)} slides:")
    for idx, slide in enumerate(slides):
        name_m = re.search(r'<p class="testimonial-right-item-p"[^>]*>(.*?)</p>', slide)
        text_m = re.search(r'<p class="culinary-right-item-text"[^>]*>(.*?)</p>', slide)
        name = name_m.group(1) if name_m else "Not found"
        text = text_m.group(1) if text_m else "Not found"
        print(f"Slide {idx+1}:")
        print(f"  Name: {name}")
        print(f"  Text: {text}")
        print()
else:
    print("Testimonial not found.")
