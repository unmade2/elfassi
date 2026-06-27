"""Remove all Webflow branding from the website."""
import os

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
PAGES = os.path.join(BASE, "pages")

def read(p): return open(p,"r",encoding="utf-8").read()
def write(p,c): open(p,"w",encoding="utf-8").write(c)

all_html = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith('.html')]
all_html += [os.path.join(PAGES, f) for f in os.listdir(PAGES) if f.endswith('.html')]

count = 0
for fpath in all_html:
    c = read(fpath)
    changed = False
    
    # 1. Remove "Made in Webflow" badge
    if 'class="w-webflow-badge"' in c:
        import re
        c = re.sub(r'<a[^>]*class="w-webflow-badge"[^>]*>.*?</a>', '', c, flags=re.DOTALL)
        changed = True
    
    # 2. Remove Webflow from titles
    c_new = c.replace(' - Webflow Ecommerce Website Template', ' - ElFassi')
    c_new = c_new.replace(' - Webflow HTML website template', ' - ElFassi')
    c_new = c_new.replace(' - Webflow HTML Website Template', ' - ElFassi')
    c_new = c_new.replace('Webflow Ecommerce Website Template', 'ElFassi Moroccan Restaurant')
    c_new = c_new.replace('Webflow HTML website template', 'ElFassi Moroccan Restaurant')
    if c_new != c:
        c = c_new
        changed = True
    
    # 3. Remove Webflow generator meta tag
    if 'content="Webflow" name="generator"' in c:
        c = c.replace('<meta content="Webflow" name="generator">', '')
        changed = True
    
    # 4. Hide the badge via CSS (backup approach)
    if '<style></style></head>' in c and '.w-webflow-badge' not in c:
        c = c.replace('<style></style></head>', '<style>.w-webflow-badge{display:none!important;}</style></head>')
        changed = True
    elif '<style>' in c and '.w-webflow-badge' not in c:
        # Add to existing style block
        c = c.replace('</style></head>', '.w-webflow-badge{display:none!important;}</style></head>', 1)
        changed = True
    
    if changed:
        write(fpath, c)
        count += 1
        print(f"  Cleaned: {os.path.basename(fpath)}")

# 5. Also add the hide rule to the main CSS file
css_path = os.path.join(BASE, "styles", "elfassi.webflow.shared.079726abe.css")
css = read(css_path)
if '.w-webflow-badge' not in css:
    css += '\n.w-webflow-badge{display:none!important;}\n'
    write(css_path, css)
    print("  Added hide rule to main CSS")

print(f"\nDone! Cleaned {count} HTML files.")
