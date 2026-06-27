import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*testimonial[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    sect_html = m.group(1)
    print("=== Slider Mask ===")
    mask_match = re.search(r'<div class="mask w-slider-mask"[^>]*>(.*?)</div>\s*<div class="left-arrow', sect_html, re.DOTALL)
    if mask_match:
        mask_html = mask_match.group(1)
        slides = re.findall(r'(<div class="w-slide"[^>]*>.*?</div>)', mask_html, re.DOTALL)
        print(f"Found {len(slides)} slides:")
        for idx, slide in enumerate(slides):
            print(f"Slide {idx+1}:")
            print(slide[:500])
            print("...")
    else:
        print("Mask not found or no left-arrow separator.")
        # Try finding all w-slides
        slides = re.findall(r'(<div class="w-slide"[^>]*>.*?</div>)', sect_html, re.DOTALL)
        print(f"Found {len(slides)} slides:")
        for idx, slide in enumerate(slides):
            print(f"Slide {idx+1}:")
            print(slide[:500])
            print("...")
else:
    print("Testimonial not found.")
