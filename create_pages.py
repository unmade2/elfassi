"""Create new pages: Catering, Blog (+ 3 articles), This Chick Is Raw (orange theme)."""
import os, re

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
PAGES = os.path.join(BASE, "pages")

def read(p): return open(p,"r",encoding="utf-8").read()
def write(p,c): open(p,"w",encoding="utf-8").write(c)

# Load template parts from couscous-chicken.html
T = read(os.path.join(PAGES, "couscous-chicken.html"))
HEAD_END = T.find('<body')
HEAD = T[:HEAD_END]
BODY_START = T.find('<body')
HDR_END = T.find('<section class="page-title')
HEADER = T[BODY_START:HDR_END]
FTR_START = T.find('<section class="footer">')
FTR_END = T.find('</html>') + len('</html>')
FOOTER = T[FTR_START:FTR_END]

def make_head(title, desc):
    h = HEAD
    h = re.sub(r'<title>.*?</title>', f'<title>{title} - ElFassi</title>', h)
    h = re.sub(r'content="[^"]*" name="description"', f'content="{desc}" name="description"', h)
    # Remove product-specific attributes
    h = re.sub(r'data-wf-collection="[^"]*"', '', h)
    h = re.sub(r'data-wf-item-slug="[^"]*"', '', h)
    # Replace JSON-LD
    js = h.find('<script type="application/ld+json">')
    je = h.find('</script>', js) + len('</script>')
    h = h[:js] + f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebPage","name":"{title}","description":"{desc}"}}</script>' + h[je:]
    return h

def make_header_nav(current=""):
    hdr = HEADER
    hdr = hdr.replace('aria-current="page" ', '')
    hdr = hdr.replace(' w--current', '')
    return hdr

def page(title, desc, body_html, extra_css=""):
    h = make_head(title, desc)
    if extra_css:
        h = h.replace('<style></style>', f'<style>{extra_css}</style>')
    return h + make_header_nav() + body_html + FOOTER

# ============================================================
# 1. CATERING PAGE
# ============================================================
catering_body = '''<section class="page-title _03"><div class="w-layout-blockcontainer container w-container"><div class="page-title-row"><h1 class="page-title-text two">Catering Services</h1><p class="page-title-text-two">Bring the authentic flavors of ElFassi to your next event. From intimate gatherings to grand celebrations, we cater with passion.</p></div></div></section>
<section class="menu"><div class="w-layout-blockcontainer container w-container">
<div class="menu-row"><div class="section-title-wrap style-two"><p class="section-subtitle">Our Services</p><h2 class="section-title center _02">What We Offer</h2></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;width:100%;">
<div style="background:var(--_colors---color-primary-light);padding:40px;border-radius:0;"><h3 style="font-family:'Gilda Display',serif;color:var(--_colors---color-text-primary);font-size:24px;margin-bottom:16px;">Corporate Events</h3><p style="color:var(--_colors---color-text-primary);font-size:16px;line-height:1.6;">Impress your colleagues and clients with a curated Moroccan feast. We handle everything from setup to service, bringing warmth and flavor to your corporate gatherings.</p><p style="font-family:'Gilda Display',serif;color:var(--_colors---color-secondary);font-size:20px;margin-top:20px;">Starting from $25/person</p></div>
<div style="background:var(--_colors---color-primary-light);padding:40px;border-radius:0;"><h3 style="font-family:'Gilda Display',serif;color:var(--_colors---color-text-primary);font-size:24px;margin-bottom:16px;">Private Parties</h3><p style="color:var(--_colors---color-text-primary);font-size:16px;line-height:1.6;">Celebrate birthdays, anniversaries, and milestones with our authentic Moroccan cuisine. Customizable menus tailored to your preferences and dietary needs.</p><p style="font-family:'Gilda Display',serif;color:var(--_colors---color-secondary);font-size:20px;margin-top:20px;">Starting from $30/person</p></div>
<div style="background:var(--_colors---color-primary-light);padding:40px;border-radius:0;"><h3 style="font-family:'Gilda Display',serif;color:var(--_colors---color-text-primary);font-size:24px;margin-bottom:16px;">Wedding Catering</h3><p style="color:var(--_colors---color-text-primary);font-size:16px;line-height:1.6;">Make your special day unforgettable with our wedding catering packages. From traditional Moroccan spreads to modern fusion menus, we create memorable dining experiences.</p><p style="font-family:'Gilda Display',serif;color:var(--_colors---color-secondary);font-size:20px;margin-top:20px;">Custom pricing available</p></div>
<div style="background:var(--_colors---color-primary-light);padding:40px;border-radius:0;"><h3 style="font-family:'Gilda Display',serif;color:var(--_colors---color-text-primary);font-size:24px;margin-bottom:16px;">Dine-In Experience</h3><p style="color:var(--_colors---color-text-primary);font-size:16px;line-height:1.6;">Reserve our restaurant for exclusive private dining. Enjoy the full ElFassi atmosphere with personalized service, custom menus, and a dedicated team for your group.</p><p style="font-family:'Gilda Display',serif;color:var(--_colors---color-secondary);font-size:20px;margin-top:20px;">Contact us for details</p></div>
</div></div>

<div class="menu-row two"><div class="section-title-wrap style-two"><p class="section-subtitle">How It Works</p><h2 class="section-title center _02">Book Your Catering</h2></div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:30px;width:100%;text-align:center;">
<div style="padding:30px;"><div style="font-family:'Gilda Display',serif;font-size:48px;color:var(--_colors---color-secondary);margin-bottom:16px;">01</div><h3 style="font-family:'Gilda Display',serif;color:var(--_colors---color-text-primary);font-size:22px;margin-bottom:12px;">Contact Us</h3><p style="color:var(--_colors---color-primary-light);font-size:15px;line-height:1.6;">Reach out via phone at 561-806-4631 or fill out our contact form with your event details.</p></div>
<div style="padding:30px;"><div style="font-family:'Gilda Display',serif;font-size:48px;color:var(--_colors---color-secondary);margin-bottom:16px;">02</div><h3 style="font-family:'Gilda Display',serif;color:var(--_colors---color-text-primary);font-size:22px;margin-bottom:12px;">Customize Menu</h3><p style="color:var(--_colors---color-primary-light);font-size:15px;line-height:1.6;">Work with our chefs to create the perfect Moroccan menu for your event and dietary requirements.</p></div>
<div style="padding:30px;"><div style="font-family:'Gilda Display',serif;font-size:48px;color:var(--_colors---color-secondary);margin-bottom:16px;">03</div><h3 style="font-family:'Gilda Display',serif;color:var(--_colors---color-text-primary);font-size:22px;margin-bottom:12px;">Enjoy the Feast</h3><p style="color:var(--_colors---color-primary-light);font-size:15px;line-height:1.6;">Sit back and let us handle everything. From preparation to presentation, we bring ElFassi to you.</p></div>
</div></div>
</div></section>'''

write(os.path.join(PAGES, "catering.html"), page("Catering Services", "Professional Moroccan catering for corporate events, private parties, and weddings in Boynton Beach, FL.", catering_body))
print("Created: catering.html")

# ============================================================
# 2. BLOG PAGE + 3 ARTICLES
# ============================================================
blog_articles = [
    ("blog-article-1", "The Art of Moroccan Couscous", "Couscous is more than just a dish — it's a Friday tradition, a family gathering, and a labor of love. In Moroccan culture, preparing couscous is an art passed down through generations. The semolina grains are hand-rolled, steamed multiple times in a special couscoussier, and topped with a rich stew of vegetables, chickpeas, and tender meat. At ElFassi, we honor this tradition by preparing our couscous using time-tested methods. Each grain is perfectly steamed to fluffy perfection, served with your choice of chicken, lamb, or seasonal vegetables. The secret lies in the seven-vegetable broth, slow-simmered with saffron, ginger, and turmeric — creating layers of flavor that transport you straight to a Moroccan home kitchen.", "2026-04-15"),
    ("blog-article-2", "Tajine: The Soul of Moroccan Cooking", "The tajine is both a cooking vessel and a dish that embodies the soul of Moroccan cuisine. Named after the conical clay pot in which it's prepared, the tajine allows ingredients to slow-cook in their own juices, creating incredibly tender, aromatic meals. Our lamb tajine features premium cuts slow-cooked with preserved lemons and Kalamata olives — a classic combination that has defined Moroccan gastronomy for centuries. The gentle, even heat of the tajine pot ensures that every bite melts in your mouth. Whether you choose chicken with preserved lemons, vegetable with seasonal produce, or our signature lamb, each tajine at ElFassi tells a story of patience, tradition, and love for authentic Moroccan flavors.", "2026-04-20"),
    ("blog-article-3", "Moroccan Mint Tea: More Than a Drink", "In Morocco, mint tea isn't just a beverage — it's a symbol of hospitality, friendship, and warmth. Known as 'Atay Nana,' this refreshing drink is prepared with Chinese gunpowder green tea, generous bunches of fresh spearmint, and sugar. The preparation is a ceremony in itself: the tea is poured from a height to create a frothy top, and it's always served three times — as the proverb goes, 'The first glass is gentle as life, the second is strong as love, the third is bitter as death.' At ElFassi, we serve our mint tea in traditional Moroccan glasses, prepared fresh to order. It's the perfect complement to any meal, or simply a warm way to welcome you to our restaurant.", "2026-04-25"),
]

# Blog listing page
blog_items = ""
for slug, title, content, date in blog_articles:
    excerpt = content[:180] + "..."
    blog_items += f'''<div role="listitem" class="menu-collection w-dyn-item"><a href="../pages/{slug}.html" class="menu-collection-link w-inline-block"><div class="menu-collection-item"><div class="menu-collection-img-wrap"><img loading="lazy" src="../images/699eb675fe2588dce3fb4105_prodect-1.avif" alt="{title}" class="menu-collection-img"></div><div class="menu-collection-item-right"><div class="menu-collection-item-right-text-wrap"><div class="menu-collection-item-right-title">{title}</div><div class="menu-collection-item-right-text">{excerpt}</div></div><div class="menu-collection-item-pricing">{date}</div></div></div></a></div>'''

blog_body = f'''<section class="page-title _03"><div class="w-layout-blockcontainer container w-container"><div class="page-title-row"><h1 class="page-title-text two">Our Blog</h1><p class="page-title-text-two">Stories, recipes, and insights from the world of Moroccan cuisine.</p></div></div></section>
<section class="menu"><div class="w-layout-blockcontainer container w-container"><div class="menu-row"><div class="section-title-wrap style-two"><p class="section-subtitle">Latest Posts</p><h2 class="section-title center _02">From Our Kitchen</h2></div><div class="menu-item-wrap"><div class="menu-collection-list-wrapper w-dyn-list"><div role="list" class="menu-collection-list w-dyn-items">{blog_items}</div></div></div></div></div></section>'''

write(os.path.join(PAGES, "blog.html"), page("Blog", "Stories, recipes, and insights from ElFassi — authentic Moroccan cuisine in Boynton Beach, FL.", blog_body))
print("Created: blog.html")

# Individual blog articles
for slug, title, content, date in blog_articles:
    paragraphs = content.split('. ')
    mid = len(paragraphs) // 2
    p1 = '. '.join(paragraphs[:mid]) + '.'
    p2 = '. '.join(paragraphs[mid:])
    
    art_body = f'''<section class="page-title _03"><div class="w-layout-blockcontainer container w-container"><div class="page-title-row"><h1 class="page-title-text two">{title}</h1><p class="page-title-text-two">Published on {date} · ElFassi Blog</p></div></div></section>
<section class="product-single"><div class="w-layout-blockcontainer container w-container"><div style="max-width:800px;margin:0 auto;padding:40px 0;">
<div style="margin-bottom:40px;"><img loading="lazy" src="../images/699eb675fe2588dce3fb4105_prodect-1.avif" alt="{title}" style="width:100%;height:400px;object-fit:cover;border-radius:0;"></div>
<div style="font-family:var(--_size---body--font-family);color:var(--_colors---color-primary-light);font-size:18px;line-height:1.8;">
<p style="margin-bottom:24px;">{p1}</p>
<p style="margin-bottom:24px;">{p2}</p>
</div>
<div style="border-top:1px solid var(--_colors---color-border-default);padding-top:30px;margin-top:40px;">
<a href="../pages/blog.html" style="font-family:'Gilda Display',serif;color:var(--_colors---color-secondary);font-size:18px;text-decoration:none;">← Back to Blog</a>
</div>
</div></div></section>'''
    
    write(os.path.join(PAGES, f"{slug}.html"), page(title, content[:160], art_body))
    print(f"Created: {slug}.html")

# ============================================================
# 3. THIS CHICK IS RAW PAGE (Orange themed)
# ============================================================
orange_css = '''
.tcir-hero { background: linear-gradient(135deg, #E8740C 0%, #F5A623 100%); padding: 80px 20px; text-align: center; }
.tcir-hero h1 { font-family: 'Gilda Display', serif; color: #fff; font-size: 52px; margin-bottom: 16px; }
.tcir-hero p { color: #fff; font-size: 18px; line-height: 1.6; max-width: 700px; margin: 0 auto; opacity: 0.9; }
.tcir-about { padding: 80px 20px; }
.tcir-about-inner { max-width: 940px; margin: 0 auto; display: flex; gap: 60px; align-items: center; }
.tcir-about-text h2 { font-family: 'Gilda Display', serif; color: #E8740C; font-size: 36px; margin-bottom: 20px; }
.tcir-about-text p { color: var(--_colors---color-primary-light); font-size: 16px; line-height: 1.8; margin-bottom: 16px; }
.tcir-products { padding: 80px 20px; background: #FFF8F0; }
.tcir-products-title { text-align: center; margin-bottom: 50px; }
.tcir-products-title p { color: #E8740C; font-size: 14px; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 8px; }
.tcir-products-title h2 { font-family: 'Gilda Display', serif; color: var(--_colors---color-text-primary); font-size: 36px; }
.tcir-grid { max-width: 940px; margin: 0 auto; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 24px; }
.tcir-card { background: #fff; padding: 30px; text-align: center; border: 1px solid #F5D6B0; transition: transform 0.3s, box-shadow 0.3s; }
.tcir-card:hover { transform: translateY(-5px); box-shadow: 0 10px 30px rgba(232,116,12,0.15); }
.tcir-card-icon { width: 80px; height: 80px; background: linear-gradient(135deg, #E8740C, #F5A623); border-radius: 50%; margin: 0 auto 20px; display: flex; align-items: center; justify-content: center; font-size: 36px; color: #fff; }
.tcir-card h3 { font-family: 'Gilda Display', serif; color: var(--_colors---color-text-primary); font-size: 20px; margin-bottom: 12px; }
.tcir-card p { color: var(--_colors---color-primary-light); font-size: 14px; line-height: 1.6; margin-bottom: 16px; }
.tcir-card .tcir-price { font-family: 'Gilda Display', serif; color: #E8740C; font-size: 22px; }
.tcir-cta { background: linear-gradient(135deg, #E8740C 0%, #D4680A 100%); padding: 60px 20px; text-align: center; }
.tcir-cta h2 { font-family: 'Gilda Display', serif; color: #fff; font-size: 32px; margin-bottom: 16px; }
.tcir-cta p { color: #fff; opacity: 0.9; font-size: 16px; margin-bottom: 24px; }
.tcir-cta a { display: inline-block; background: #fff; color: #E8740C; font-family: 'Gilda Display', serif; font-size: 16px; padding: 14px 40px; text-decoration: none; text-transform: uppercase; letter-spacing: 1px; transition: background 0.3s, color 0.3s; }
.tcir-cta a:hover { background: var(--_colors---color-text-primary); color: #fff; }
'''

tcir_body = '''<section class="tcir-hero"><div class="w-layout-blockcontainer container w-container">
<h1>This Chick Is Raw</h1>
<p>A family brand by ElFassi — bringing you premium probiotic products for a healthier, more vibrant life. Available exclusively at our Boynton Beach location.</p>
</div></section>

<section class="tcir-about"><div class="tcir-about-inner">
<div class="tcir-about-text" style="flex:1;">
<h2>About This Chick Is Raw</h2>
<p>Born from the ElFassi family's passion for wholesome, natural foods, <strong>This Chick Is Raw</strong> is our line of artisanal probiotic products. We believe that great health starts in the gut, and our products are crafted using traditional fermentation methods passed down through generations.</p>
<p>Every product is made with organic, locally-sourced ingredients and packed with live cultures to support your digestive health, boost immunity, and bring natural energy to your day. Available for purchase at our Boynton Beach restaurant.</p>
<p style="color:#E8740C;font-family:'Gilda Display',serif;font-size:18px;margin-top:24px;">🌿 100% Natural · Probiotic Rich · Family Made</p>
</div>
<div style="flex:1;"><img loading="lazy" src="../images/699eb675fe2588dce3fb4105_prodect-1.avif" alt="This Chick Is Raw Products" style="width:100%;height:350px;object-fit:cover;border:4px solid #F5A623;"></div>
</div></section>

<section class="tcir-products"><div class="w-layout-blockcontainer container w-container">
<div class="tcir-products-title"><p>Our Products</p><h2>Featured Probiotic Products</h2></div>
<div class="tcir-grid">
<div class="tcir-card"><div class="tcir-card-icon">🥤</div><h3>Raw Kombucha</h3><p>Naturally fermented tea with live cultures, available in Ginger Lemon, Berry Blast, and Moroccan Mint flavors.</p><div class="tcir-price">$8.00</div></div>
<div class="tcir-card"><div class="tcir-card-icon">🥗</div><h3>Fermented Vegetables</h3><p>Traditional lacto-fermented vegetables including carrots, beets, and cabbage with Moroccan spices.</p><div class="tcir-price">$12.00</div></div>
<div class="tcir-card"><div class="tcir-card-icon">🫙</div><h3>Probiotic Pickles</h3><p>Crunchy, tangy pickles fermented the old-fashioned way — no vinegar, just salt, water, and time.</p><div class="tcir-price">$10.00</div></div>
<div class="tcir-card"><div class="tcir-card-icon">🍯</div><h3>Raw Honey Blend</h3><p>Pure raw honey infused with turmeric and ginger — a natural immune booster with anti-inflammatory benefits.</p><div class="tcir-price">$15.00</div></div>
<div class="tcir-card"><div class="tcir-card-icon">🥛</div><h3>Kefir Drinks</h3><p>Creamy probiotic kefir made from organic milk, available in plain, vanilla, and Moroccan spice flavors.</p><div class="tcir-price">$7.00</div></div>
<div class="tcir-card"><div class="tcir-card-icon">🌱</div><h3>Probiotic Shots</h3><p>Concentrated probiotic shots with apple cider vinegar, turmeric, and live cultures for daily wellness.</p><div class="tcir-price">$5.00</div></div>
</div>
</div></section>

<section class="tcir-cta"><div class="w-layout-blockcontainer container w-container">
<h2>Available at ElFassi Restaurant</h2>
<p>Visit us in Boynton Beach, FL to try our full range of probiotic products. Call 561-806-4631 for orders.</p>
<a href="../pages/contact.html">Get In Touch</a>
</div></section>'''

write(os.path.join(PAGES, "this-chick-is-raw.html"), page("This Chick Is Raw", "This Chick Is Raw — premium probiotic products by the ElFassi family. Kombucha, fermented vegetables, kefir, and more.", tcir_body, orange_css))
print("Created: this-chick-is-raw.html")

# ============================================================
# 4. UPDATE NAVIGATION across all pages to include new links
# ============================================================
print("\nUpdating navigation across all pages...")

# Add Catering, Blog, and TCIR links to footer across all pages
all_html = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith('.html')]
all_html += [os.path.join(PAGES, f) for f in os.listdir(PAGES) if f.endswith('.html')]

for fpath in all_html:
    c = read(fpath)
    changed = False
    
    # Add new links to footer - find the first footer link group and add new pages
    old_footer_links = '''<a href="../pages/styleguide.html" class="footer-link-3">Style guide</a><a href="../pages/licenses.html" class="footer-link-3">Licensing</a><a href="../pages/change-log.html" class="footer-link-3">Change log</a>'''
    new_footer_links = '''<a href="../pages/catering.html" class="footer-link-3">Catering</a><a href="../pages/blog.html" class="footer-link-3">Blog</a><a href="../pages/this-chick-is-raw.html" class="footer-link-3">This Chick Is Raw</a>'''
    
    if old_footer_links in c and new_footer_links not in c:
        c = c.replace(old_footer_links, new_footer_links)
        changed = True
    
    # Also for index.html which uses ./pages/ paths
    old_idx = '''<a href="./pages/styleguide.html" class="footer-link-3">Style guide</a><a href="./pages/licenses.html" class="footer-link-3">Licensing</a><a href="./pages/change-log.html" class="footer-link-3">Change log</a>'''
    new_idx = '''<a href="./pages/catering.html" class="footer-link-3">Catering</a><a href="./pages/blog.html" class="footer-link-3">Blog</a><a href="./pages/this-chick-is-raw.html" class="footer-link-3">This Chick Is Raw</a>'''
    
    if old_idx in c and new_idx not in c:
        c = c.replace(old_idx, new_idx)
        changed = True
    
    if changed:
        write(fpath, c)
        print(f"  Updated footer: {os.path.basename(fpath)}")

print("\n=== ALL PAGES CREATED ===")
