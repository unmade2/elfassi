import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Let's find all tags that have a class and style attribute
# We want to see style="..." in each section. Let's segment by section.
sections = [
    ("header-section", r'<div[^>]*class="[^"]*header-section[^"]*"[^>]*>.*?<section'),
    ("hero", r'<section[^>]*class="[^"]*hero[^"]*"[^>]*>.*?(?=<section)'),
    ("about", r'<section[^>]*class="[^"]*about[^"]*"[^>]*>.*?(?=<section)'),
    ("signature", r'<section[^>]*class="[^"]*signature[^"]*"[^>]*>.*?(?=<section)'),
    ("testimonial", r'<section[^>]*class="[^"]*testimonial[^"]*"[^>]*>.*?(?=<section)'),
    ("services-section", r'<section[^>]*class="[^"]*services-section[^"]*"[^>]*>.*?(?=<section)'),
    ("cta-contact", r'<section[^>]*class="[^"]*cta-contact[^"]*"[^>]*>.*?(?=<section)'),
    ("blog", r'<section[^>]*class="[^"]*blog[^"]*"[^>]*>.*?(?=<section)'),
    ("footer", r'<section[^>]*class="[^"]*footer[^"]*"[^>]*>.*?</html>')
]

for name, pattern in sections:
    print(f"\n=== Section: {name} ===")
    m = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
    if m:
        sect_html = m.group(0)
        styles = re.findall(r'<[a-zA-Z0-9\-]+[^>]*style="([^"]*)"[^>]*>', sect_html)
        if styles:
            print(f"Found {len(styles)} style attributes:")
            for idx, sty in enumerate(styles[:20]): # Limit to first 20 to avoid overwhelm
                print(f"  [{idx+1}] {sty}")
            if len(styles) > 20:
                print(f"  ... and {len(styles) - 20} more.")
        else:
            print("No style attributes found.")
    else:
        # Fallback to search plain section name
        print(f"Could not parse section structure for '{name}' using pattern.")
