import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'(<section[^>]*class="[^"]*blog[^"]*"[^>]*>.*?</section>)', content, re.DOTALL)
if m:
    with open("scratch/blog_section.html", "w", encoding="utf-8") as out:
        out.write(m.group(1))
    print("Successfully extracted blog section to scratch/blog_section.html!")
else:
    print("Blog section not found!")
