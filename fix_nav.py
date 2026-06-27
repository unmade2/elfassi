"""
Redesign navbar: centered logo, links on left/right, remove cart, add hover states.
Reference: Home | Menu | About | [LOGO] | Contact | Blog | TCIR  + [Reserve a Table] button
"""
import os, re

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
PAGES = os.path.join(BASE, "pages")

def read(p): return open(p,"r",encoding="utf-8").read()
def write(p,c): open(p,"w",encoding="utf-8").write(c)

# ============================================================
# 1. ADD NAV STYLES TO CSS
# ============================================================
print("=== Adding nav styles to CSS ===")
css_path = os.path.join(BASE, "styles", "elfassi.webflow.shared.079726abe.css")
css = read(css_path)

nav_css = """
/* ===== CUSTOM NAV REDESIGN ===== */
.header-section { position: relative; z-index: 100; }
.header-wrap { padding: 0; }
.navbar { display: flex; align-items: center; justify-content: space-between; padding: 16px 0; }
.header-item-left { order: 2; flex: 0 0 auto; display: flex; justify-content: center; }
.header-logo { height: 44px; width: auto; }
.menu-wrap { order: 1; flex: 1; display: flex; justify-content: flex-start; }
.nav-menu { display: flex !important; align-items: center; gap: 28px; }
.header-item-right { order: 3; flex: 1; display: flex; justify-content: flex-end; align-items: center; }
.header-cart-wrap { display: none !important; }

/* Nav link styles */
.navigation._02, .navigation._03 {
  font-family: 'Source Sans 3', sans-serif;
  font-size: 14px;
  font-weight: 400;
  letter-spacing: 0.5px;
  color: var(--_colors---color-text-primary);
  text-decoration: none;
  position: relative;
  padding: 4px 0;
  transition: color 0.3s ease;
}
.navigation._02::after, .navigation._03::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 0;
  height: 1px;
  background-color: var(--_colors---color-secondary);
  transition: width 0.3s ease;
}
.navigation._02:hover, .navigation._03:hover {
  color: var(--_colors---color-secondary) !important;
}
.navigation._02:hover::after, .navigation._03:hover::after {
  width: 100%;
}
.navigation._02.w--current, .navigation._03.w--current {
  color: var(--_colors---color-secondary) !important;
}
.navigation._02.w--current::after, .navigation._03.w--current::after {
  width: 100%;
}

/* Reserve button style */
.header-btn .navigation {
  font-family: 'Source Sans 3', sans-serif !important;
  font-size: 12px !important;
  font-weight: 600 !important;
  letter-spacing: 1.5px !important;
  text-transform: uppercase !important;
  color: var(--_colors---color-text-primary) !important;
  border: 1px solid var(--_colors---color-text-primary) !important;
  padding: 10px 24px !important;
  transition: all 0.3s ease !important;
  white-space: nowrap;
}
.header-btn .navigation:hover {
  background-color: var(--_colors---color-secondary) !important;
  border-color: var(--_colors---color-secondary) !important;
  color: #fff !important;
}
.header-btn .navigation::after { display: none !important; }
/* ===== END NAV REDESIGN ===== */
"""

if '/* ===== CUSTOM NAV REDESIGN =====' not in css:
    css += nav_css
    write(css_path, css)
    print("  Added nav styles to CSS")
else:
    print("  Nav styles already exist in CSS")

# ============================================================
# 2. REMOVE CART HTML FROM ALL PAGES
# ============================================================
print("\n=== Removing cart from all pages ===")

all_html = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith('.html')]
all_html += [os.path.join(PAGES, f) for f in os.listdir(PAGES) if f.endswith('.html')]

for fpath in all_html:
    c = read(fpath)
    orig = c
    
    # Remove the entire cart wrapper div
    # Pattern: <div data-open-product="" data-wf-cart-type="modal" ... </div></div></div></div>
    # The cart starts with data-wf-cart-type="modal" and contains the GraphQL query
    cart_start = c.find('data-wf-cart-type="modal"')
    if cart_start > 0:
        # Find the opening div tag
        div_start = c.rfind('<div', 0, cart_start)
        
        # We need to find where the cart wrapper ends.
        # The cart wrapper closes after several nested divs, ending before the mobile menu button
        mobile_btn = c.find('class="mobile-menu-btn', cart_start)
        if mobile_btn > 0:
            # Find the </div> just before the mobile button's opening <div
            div_before_mobile = c.rfind('</div>', cart_start, mobile_btn)
            if div_before_mobile > 0:
                cart_html = c[div_start:div_before_mobile + len('</div>')]
                c = c[:div_start] + c[div_before_mobile + len('</div>'):]
    
    if c != orig:
        write(fpath, c)
        print(f"  Removed cart: {os.path.basename(fpath)}")

print("\n=== ALL DONE ===")
