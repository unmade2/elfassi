import os
import re

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
PAGES = os.path.join(BASE, "pages")

# List all HTML files in BASE and PAGES
all_html = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith('.html')]
all_html += [os.path.join(PAGES, f) for f in os.listdir(PAGES) if f.endswith('.html')]

count = 0
for fpath in all_html:
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace Pistroa/Pistora -> ElFassi (matching case if possible, but let's just do standard replacements)
    # We will do case-sensitive for the capitalized version, and lowercase for URLs.
    
    new_content = content.replace("Pistroa", "ElFassi")
    new_content = new_content.replace("pistroa", "elfassi")
    new_content = new_content.replace("PISTROA", "ELFASSI")
    
    # Also handle the misspelling "Pistora" just in case
    new_content = new_content.replace("Pistora", "ElFassi")
    new_content = new_content.replace("pistora", "elfassi")
    new_content = new_content.replace("PISTORA", "ELFASSI")
    
    if new_content != content:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {os.path.basename(fpath)}")
        count += 1

print(f"Done! Replaced Pistroa with ElFassi in {count} files.")
