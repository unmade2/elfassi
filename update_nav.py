"""
1. Update navbar across ALL pages to add: Catering, Blog, This Chick Is Raw
2. Add homepage blog articles to blog.html
"""
import os

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
PAGES = os.path.join(BASE, "pages")

def read(p): return open(p,"r",encoding="utf-8").read()
def write(p,c): open(p,"w",encoding="utf-8").write(c)

# ============================================================
# 1. UPDATE NAVBAR on ALL pages
# ============================================================
print("=== Updating navigation bar across all pages ===")

# Pattern for subpages (../pages/ paths, navigation _03)
old_nav_sub = '<a href="../pages/contact.html" class="navigation _03 w-nav-link">Contact</a></nav'
new_nav_sub = '<a href="../pages/contact.html" class="navigation _03 w-nav-link">Contact</a><a href="../pages/catering.html" class="navigation _03 w-nav-link">Catering</a><a href="../pages/blog.html" class="navigation _03 w-nav-link">Blog</a><a href="../pages/this-chick-is-raw.html" class="navigation _03 w-nav-link">This Chick Is Raw</a></nav'

# Pattern for index.html (./pages/ paths, navigation _02)
old_nav_idx = '<a href="./pages/contact.html" class="navigation _02 w-nav-link">Contact</a></nav'
new_nav_idx = '<a href="./pages/contact.html" class="navigation _02 w-nav-link">Contact</a><a href="./pages/catering.html" class="navigation _02 w-nav-link">Catering</a><a href="./pages/blog.html" class="navigation _02 w-nav-link">Blog</a><a href="./pages/this-chick-is-raw.html" class="navigation _02 w-nav-link">This Chick Is Raw</a></nav'

all_html = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith('.html')]
all_html += [os.path.join(PAGES, f) for f in os.listdir(PAGES) if f.endswith('.html')]

for fpath in all_html:
    c = read(fpath)
    changed = False
    
    if old_nav_sub in c and 'catering.html" class="navigation _03' not in c:
        c = c.replace(old_nav_sub, new_nav_sub)
        changed = True
    
    if old_nav_idx in c and 'catering.html" class="navigation _02' not in c:
        c = c.replace(old_nav_idx, new_nav_idx)
        changed = True
    
    if changed:
        write(fpath, c)
        print(f"  Nav updated: {os.path.basename(fpath)}")

# ============================================================
# 2. ADD HOMEPAGE BLOG ARTICLES to blog.html
# ============================================================
print("\n=== Adding homepage insights to blog page ===")

# The existing blog articles from the homepage
homepage_articles = [
    {
        "slug": "a-decade-of-culinary-artistry-elfassi-turns-10",
        "title": "A Decade of Culinary Artistry: ElFassi Turns 10",
        "excerpt": "Celebrating ten years of authentic Moroccan cuisine, from our humble beginnings to becoming Boynton Beach's beloved dining destination. A look back at the journey, the flavors, and the memories we've created together.",
        "date": "2026-03-15",
    },
    {
        "slug": "inside-the-cellar-perfect-wine-pairings-for-every-course",
        "title": "Inside the Cellar: Perfect Pairings for Every Course",
        "excerpt": "Discover the art of pairing beverages with Moroccan cuisine. From Moroccan mint tea with pastilla to fresh orange juice alongside couscous, learn how the right drink elevates every dish.",
        "date": "2026-03-20",
    },
    {
        "slug": "meet-the-chef-the-vision-behind-every-plate",
        "title": "Meet the Chef: The Vision Behind Every Plate",
        "excerpt": "Get to know the passionate chef behind ElFassi's authentic Moroccan kitchen. Their journey from Morocco to Boynton Beach, and how traditional family recipes inspire every dish on our menu.",
        "date": "2026-04-01",
    },
]

# Build the additional blog items HTML
extra_items = ""
for art in homepage_articles:
    extra_items += f'''<div role="listitem" class="menu-collection w-dyn-item"><a href="../pages/{art["slug"]}.html" class="menu-collection-link w-inline-block"><div class="menu-collection-item"><div class="menu-collection-img-wrap"><img loading="lazy" src="../images/699eb675fe2588dce3fb4105_prodect-1.avif" alt="{art["title"]}" class="menu-collection-img"></div><div class="menu-collection-item-right"><div class="menu-collection-item-right-text-wrap"><div class="menu-collection-item-right-title">{art["title"]}</div><div class="menu-collection-item-right-text">{art["excerpt"]}</div></div><div class="menu-collection-item-pricing">{art["date"]}</div></div></div></a></div>'''

# Read blog.html and add the homepage articles as a second section
blog_path = os.path.join(PAGES, "blog.html")
blog = read(blog_path)

# Add a new section before the footer for homepage insights
insights_section = f'''<div class="menu-row two"><div class="section-title-wrap style-two"><p class="section-subtitle">From Our Homepage</p><h2 class="section-title center _02">Culinary Insights</h2></div><div class="menu-item-wrap"><div class="menu-collection-list-wrapper w-dyn-list"><div role="list" class="menu-collection-list w-dyn-items">{extra_items}</div></div></div></div>'''

# Insert before closing </div></section> of the menu section
insert_point = blog.find('</div></section><section class="footer">')
if insert_point > 0:
    blog = blog[:insert_point] + insights_section + blog[insert_point:]
    write(blog_path, blog)
    print("  Added 3 homepage insights to blog.html")
else:
    print("  Could not find insertion point in blog.html")

print("\n=== ALL UPDATES COMPLETE ===")
