c = open(r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website\index.html","r",encoding="utf-8").read()

# Find the blog section
blog_start = c.find('class="blog')
blog_end = c.find('</section>', blog_start) + len('</section>')
blog_section = c[blog_start:blog_end]

# Find article titles and links
import re
links = re.findall(r'href="([^"]*)"[^>]*class="blog-collection', blog_section)
titles = re.findall(r'class="blog-collection-contant-title[^"]*"[^>]*>([^<]+)', blog_section)
print("Blog links:", links)
print("Blog titles:", titles)

# Check existing blog article pages
import os
pages_dir = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website\pages"
for f in os.listdir(pages_dir):
    if "decade" in f or "cellar" in f or "meet" in f or "chef" in f:
        print(f"Found page: {f}")

# Also check what nav looks like on the subpages
sub = open(os.path.join(pages_dir, "catering.html"), "r", encoding="utf-8").read()
nav_s = sub.find('nav-menu')
nav_e = sub.find('/nav>', nav_s) + 4
print("\nSubpage nav:", sub[nav_s:nav_e][:500])
