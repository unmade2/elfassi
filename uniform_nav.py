import os
import re

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
PAGES = os.path.join(BASE, "pages")

def read(p): return open(p, "r", encoding="utf-8").read()
def write(p, c): open(p, "w", encoding="utf-8").write(c)

# 1. Update index.html and other root pages
root_nav = '<nav role="navigation" class="nav-menu w-nav-menu"><a href="/" class="navigation _02 w-nav-link">Home</a><a href="./pages/menu.html" class="navigation _02 w-nav-link">Menu</a><a href="./pages/about.html" class="navigation _02 w-nav-link">About</a><a href="./pages/contact.html" class="navigation _02 w-nav-link">Contact</a><a href="./pages/catering.html" class="navigation _02 w-nav-link">Catering</a><a href="./pages/blog.html" class="navigation _02 w-nav-link">Blog</a><a href="./pages/this-chick-is-raw.html" class="navigation _02 w-nav-link">This Chick Is Raw</a></nav>'

for f in os.listdir(BASE):
    if f.endswith('.html'):
        fpath = os.path.join(BASE, f)
        c = read(fpath)
        # Use regex to find the <nav> block and replace it
        c = re.sub(r'<nav role="navigation" class="nav-menu w-nav-menu">.*?</nav>', root_nav, c, flags=re.DOTALL)
        write(fpath, c)

# 2. Update all pages in pages/
sub_nav = '<nav role="navigation" class="nav-menu w-nav-menu"><a href="../index.html" class="navigation _03 w-nav-link">Home</a><a href="menu.html" class="navigation _03 w-nav-link">Menu</a><a href="about.html" class="navigation _03 w-nav-link">About</a><a href="contact.html" class="navigation _03 w-nav-link">Contact</a><a href="catering.html" class="navigation _03 w-nav-link">Catering</a><a href="blog.html" class="navigation _03 w-nav-link">Blog</a><a href="this-chick-is-raw.html" class="navigation _03 w-nav-link">This Chick Is Raw</a></nav>'

for f in os.listdir(PAGES):
    if f.endswith('.html'):
        fpath = os.path.join(PAGES, f)
        c = read(fpath)
        c = re.sub(r'<nav role="navigation" class="nav-menu w-nav-menu">.*?</nav>', sub_nav, c, flags=re.DOTALL)
        write(fpath, c)

print("Navigation made uniform across all pages.")
