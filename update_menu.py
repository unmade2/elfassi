"""
Script to update ElFassi website with new Moroccan menu.
Updates: menu.html, contact.html, index.html, and product pages.
"""
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(BASE, "pages")

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# ============================================================
# 1. UPDATE CONTACT INFO across ALL HTML files
# ============================================================
def update_contact_info():
    print("=== Updating contact info across all files ===")
    replacements = [
        ('4 (555) 123-4567', '561-806-4631'),
        ('(555) 123-4567', '561-806-4631'),
        ('tel:4(555)123-4567', 'tel:561-806-4631'),
        ('123 Main St, City, Country', 'Boynton Beach, FL'),
        ('"streetAddress": "123 Main St"', '"streetAddress": "Boynton Beach"'),
        ('"addressLocality": "City"', '"addressLocality": "Boynton Beach"'),
        ('"addressCountry": "Country"', '"addressRegion": "FL", "addressCountry": "US"'),
        ('Mon-Fri, 9am–5pm', 'Open Daily'),
        ('"openingHours": "Mo-Fr 09:00-17:00"', '"openingHours": "Mo-Su 09:00-22:00"'),
        ('Your favorite spot for modern dining in the city', 'Authentic Moroccan Cuisine in Boynton Beach, FL'),
        ('Call (555) 123-4567 or email support@mail.com', 'Call 561-806-4631'),
    ]
    
    all_html = []
    for f in os.listdir(BASE):
        if f.endswith('.html'):
            all_html.append(os.path.join(BASE, f))
    for f in os.listdir(PAGES):
        if f.endswith('.html'):
            all_html.append(os.path.join(PAGES, f))
    
    for fpath in all_html:
        content = read_file(fpath)
        changed = False
        for old, new in replacements:
            if old in content:
                content = content.replace(old, new)
                changed = True
        if changed:
            write_file(fpath, content)
            print(f"  Updated: {os.path.basename(fpath)}")

# ============================================================
# 2. UPDATE MENU PAGE (menu.html)
# ============================================================
def update_menu_page():
    print("\n=== Updating menu.html ===")
    fpath = os.path.join(PAGES, "menu.html")
    content = read_file(fpath)
    
    # Update page title/description
    content = content.replace(
        'Explore our curated menu of appetizers, main courses, and desserts. From wild mushroom ravioli to chocolate fondant. Seasonal ingredients, artistic plating.',
        'Explore our authentic Moroccan menu featuring couscous, tajines, kebabs, pastilla, and traditional breakfast. Fresh ingredients, traditional recipes.'
    )
    content = content.replace('Discover the Art of Flavor', 'Discover Authentic Moroccan Cuisine')
    content = content.replace(
        'A curated journey of taste — crafted from seasonal ingredients, inspired by culture, and plated with artistic precision.',
        'A journey through Morocco — crafted from traditional recipes, inspired by our heritage, and served with warmth and hospitality.'
    )
    
    # Replace the menu section content
    # Find the <section class="menu"> and replace its inner content
    
    # Category 1: Replace "Appetisers & dips" with "Couscous & Salads"
    content = content.replace('Appetisers &amp; dips', 'Couscous &amp; Salads')
    
    # Category 2: Replace "Main courses" with "Tajines &amp; Kebabs"
    content = content.replace('Main courses', 'Tajines &amp; Kebabs')
    
    # Category 3: Replace "Dessert items" with "Desserts &amp; Drinks'
    content = content.replace('Dessert items', 'Desserts &amp; Drinks')
    
    # Update individual menu items in Category 1
    # Item 1: Wild mushroom ravioli -> Couscous Chicken
    content = content.replace('>Wild mushroom ravioli<', '>Couscous Chicken<')
    content = content.replace('Handmade pasta filled with forest mushrooms and ricotta, drizzled with sage butter.', 'Traditional Moroccan couscous served with tender chicken and seasonal vegetables.')
    content = content.replace('$&#160;56.00&#160;USD', '$&#160;20.00&#160;USD', 1)
    
    # Item 2: Wagyu tenderloin -> Couscous Lamb
    content = content.replace('>Wagyu tenderloin<', '>Couscous Lamb<')
    content = content.replace('Grilled to perfection, served with rosemary jus and roasted heirloom vegetables.', 'Fluffy couscous topped with slow-cooked lamb and aromatic Moroccan spices.')
    content = content.replace('$&#160;56.00&#160;USD', '$&#160;22.00&#160;USD', 1)
    
    # Item 3: Black truffle risotto -> Caesar Salad
    content = content.replace('>Black truffle risotto<', '>Caesar Salad<')
    content = content.replace('Earthy forest mushrooms infused with truffle essence and finished with crème fraîche.', 'Fresh romaine lettuce with chicken, parmesan, and croutons.')
    content = content.replace('$&#160;15.00&#160;USD', '$&#160;15.00&#160;USD', 1)
    
    # Item 4: Pan-seared sea bass -> Moroccan Salad
    content = content.replace('>Pan-seared sea bass<', '>Moroccan Salad<')
    content = content.replace('Flaky pastry with sweet onions, goat cheese, and thyme butter glaze.', 'Traditional salad with tomatoes, onions, cucumber, and olive oil.')
    content = content.replace('$&#160;45.00&#160;USD', '$&#160;11.00&#160;USD', 1)
    
    # Category 2 items
    # Item 5: Dark chocolate soufflé -> Lamb Tajine
    content = content.replace('>Dark chocolate soufflé<', '>Lamb Tajine<')
    content = content.replace('A delicate balance of rich cocoa and molten heart.', 'Slow cooked lamb with Moroccan spices, served in a traditional tajine.')
    content = content.replace('$&#160;56.00&#160;USD', '$&#160;19.00&#160;USD', 1)
    
    # Item 6: Handmade ricotta ravioli -> Small Chicken Tajine
    content = content.replace('>Handmade ricotta ravioli<', '>Small Chicken Tajine<')
    content = content.replace('Fresh pasta filled with ricotta and spinach, served with sage butter and parmesan crisp.', 'Tender chicken cooked in a savory Moroccan tajine with preserved lemons and olives.')
    content = content.replace('$&#160;69.00&#160;USD', '$&#160;19.00&#160;USD', 1)
    
    # Item 7: Filet mignon -> Chicken Kebab
    content = content.replace('>Filet mignon<', '>Chicken Kebab<')
    content = content.replace('Tender beef medallion with red wine reduction, garlic mash, and rosemary oil.', 'Marinated chicken skewers grilled to perfection, served with Moroccan spices.')
    content = content.replace('$&#160;74.00&#160;USD', '$&#160;16.00&#160;USD', 1)
    
    # Item 8: Duck à l' orange -> Beef Kebab
    content = content.replace(">Duck à l' orange<", '>Beef Kebab<')
    content = content.replace('Classic French-inspired dish glazed with orange reduction and herb-roasted potatoes.', 'Premium beef skewers seasoned with traditional Moroccan herbs and spices.')
    content = content.replace('$&#160;99.00&#160;USD', '$&#160;19.00&#160;USD', 1)
    
    # Category 3 items
    # Item 9: Chocolate fondant -> Baklava
    content = content.replace('>Chocolate fondant<', '>Baklava<')
    content = content.replace('Molten dark chocolate cake with vanilla bean ice cream and gold leaf accent.', 'Layers of crispy phyllo pastry filled with nuts and soaked in honey syrup.')
    content = content.replace('$&#160;54.00&#160;USD', '$&#160;7.00&#160;USD', 1)
    
    # Item 10: Pistachio crème brûlée -> Pastilla Cream
    content = content.replace('>Pistachio crème brûlée<', '>Pastilla Cream<')
    content = content.replace('Silky custard topped with caramelized sugar and crushed pistachios.', 'Delicate Moroccan pastilla filled with sweet cream and dusted with cinnamon.')
    content = content.replace('$&#160;69.00&#160;USD', '$&#160;9.00&#160;USD', 1)
    
    # Item 11: Lemon soufflé -> Moroccan Mint Tea
    content = content.replace('>Lemon soufflé<', '>Moroccan Mint Tea<')
    content = content.replace('Light, airy, and subtly tangy with a hint of vanilla cream.', 'Traditional Moroccan green tea infused with fresh mint leaves and sugar.')
    content = content.replace('$&#160;44.00&#160;USD', '$&#160;5.00&#160;USD', 1)
    
    # Item 12: Hazelnut praline mousse -> Orange Juice
    content = content.replace('>Hazelnut praline mousse<', '>Orange Juice<')
    content = content.replace('Velvety mousse layered with praline crunch and cocoa dust.', 'Freshly squeezed orange juice, served chilled.')
    content = content.replace('$&#160;19.00&#160;USD', '$&#160;7.00&#160;USD', 1)
    
    # Update links to point to renamed product pages
    content = content.replace('wild-mushroom-ravioli.html', 'couscous-chicken.html')
    content = content.replace('wagyu-tenderloin-ctr0i.html', 'couscous-lamb.html')
    content = content.replace('black-truffle-risotto-3n17f.html', 'caesar-salad.html')
    content = content.replace('pan-seared-sea-bass-m84gt.html', 'moroccan-salad.html')
    content = content.replace('dark-chocolate-souffle-qubru.html', 'lamb-tajine.html')
    
    # Fix broken "#" links for items that didn't have pages
    content = content.replace('href="#" class="menu-collection-link', 'href="../pages/lamb-tajine.html" class="menu-collection-link', 1)
    
    # Update schema.org JSON-LD
    old_schema_start = content.find('"hasMenuSection"')
    if old_schema_start > 0:
        old_schema_end = content.find(']\n    }\n  }\n}', old_schema_start)
        if old_schema_end > 0:
            new_schema = '''"hasMenuSection": [
        {
          "@type": "MenuSection",
          "name": "Couscous",
          "hasMenuItem": [
            {"@type": "MenuItem", "name": "Couscous Chicken", "description": "Traditional Moroccan couscous with chicken and vegetables.", "offers": {"@type": "Offer", "price": "20.00", "priceCurrency": "USD"}},
            {"@type": "MenuItem", "name": "Couscous Lamb", "description": "Fluffy couscous with slow-cooked lamb.", "offers": {"@type": "Offer", "price": "22.00", "priceCurrency": "USD"}},
            {"@type": "MenuItem", "name": "Vegetarian Couscous", "description": "Couscous with seasonal vegetables.", "offers": {"@type": "Offer", "price": "18.00", "priceCurrency": "USD"}}
          ]
        },
        {
          "@type": "MenuSection",
          "name": "Tajines",
          "hasMenuItem": [
            {"@type": "MenuItem", "name": "Small Chicken Tajine", "offers": {"@type": "Offer", "price": "19.00", "priceCurrency": "USD"}},
            {"@type": "MenuItem", "name": "Lamb Tajine", "description": "Slow cooked with Moroccan spices.", "offers": {"@type": "Offer", "price": "19.00", "priceCurrency": "USD"}},
            {"@type": "MenuItem", "name": "Vegetable Tajine", "offers": {"@type": "Offer", "price": "15.00", "priceCurrency": "USD"}}
          ]
        },
        {
          "@type": "MenuSection",
          "name": "Desserts & Drinks",
          "hasMenuItem": [
            {"@type": "MenuItem", "name": "Baklava", "offers": {"@type": "Offer", "price": "7.00", "priceCurrency": "USD"}},
            {"@type": "MenuItem", "name": "Moroccan Mint Tea", "offers": {"@type": "Offer", "price": "5.00", "priceCurrency": "USD"}},
            {"@type": "MenuItem", "name": "Orange Juice", "offers": {"@type": "Offer", "price": "7.00", "priceCurrency": "USD"}}
          ]
        }
      ]
    }
  }
}'''
            content = content[:old_schema_start] + new_schema
            # Find the closing script tag after
            rest_idx = content.find('</script>', old_schema_start + len(new_schema))
            if rest_idx < 0:
                # Schema was at end of block, re-add closing
                pass
    
    write_file(fpath, content)
    print("  Updated menu.html")

# ============================================================
# 3. CREATE/RENAME PRODUCT PAGES
# ============================================================
def create_product_pages():
    print("\n=== Creating product pages ===")
    
    # Map: (source_template, new_filename, dish_name, description, price, ingredients)
    pages = [
        ("wild-mushroom-ravioli.html", "couscous-chicken.html", 
         "Couscous Chicken", "Traditional Moroccan couscous served with tender chicken and seasonal vegetables.", "20.00",
         ["Semolina Couscous", "Chicken", "Chickpeas", "Zucchini", "Carrots", "Turnips"]),
        ("wagyu-tenderloin-ctr0i.html", "couscous-lamb.html",
         "Couscous Lamb", "Fluffy couscous topped with slow-cooked lamb and aromatic Moroccan spices.", "22.00",
         ["Semolina Couscous", "Lamb", "Chickpeas", "Onions", "Raisins", "Moroccan Spices"]),
        ("black-truffle-risotto-3n17f.html", "caesar-salad.html",
         "Caesar Salad", "Fresh romaine lettuce with chicken, parmesan, and croutons.", "15.00",
         ["Romaine Lettuce", "Chicken Breast", "Parmesan", "Croutons", "Caesar Dressing", "Lemon"]),
        ("pan-seared-sea-bass-m84gt.html", "moroccan-salad.html",
         "Moroccan Salad", "Traditional salad with tomatoes, onions, cucumber, and olive oil.", "11.00",
         ["Tomatoes", "Onions", "Cucumber", "Olive Oil", "Lemon Juice", "Fresh Herbs"]),
        ("dark-chocolate-souffle-qubru.html", "lamb-tajine.html",
         "Lamb Tajine", "Slow cooked lamb with Moroccan spices, served in a traditional tajine.", "19.00",
         ["Lamb", "Preserved Lemons", "Olives", "Onions", "Moroccan Spices", "Fresh Cilantro"]),
    ]
    
    for src, dst, name, desc, price, ingredients in pages:
        src_path = os.path.join(PAGES, src)
        dst_path = os.path.join(PAGES, dst)
        
        if not os.path.exists(src_path):
            print(f"  WARNING: Source {src} not found, skipping")
            continue
        
        content = read_file(src_path)
        
        # Get old dish name from the source file
        old_names = {
            "wild-mushroom-ravioli.html": "Wild mushroom ravioli",
            "wagyu-tenderloin-ctr0i.html": "Wagyu tenderloin", 
            "black-truffle-risotto-3n17f.html": "Black truffle risotto",
            "pan-seared-sea-bass-m84gt.html": "Pan-seared sea bass",
            "dark-chocolate-souffle-qubru.html": "Dark chocolate soufflé",
        }
        old_name = old_names.get(src, "")
        old_descs = {
            "wild-mushroom-ravioli.html": "Handmade pasta filled with forest mushrooms and ricotta, drizzled with sage butter.",
            "wagyu-tenderloin-ctr0i.html": "Grilled to perfection, served with rosemary jus and roasted heirloom vegetables.",
            "black-truffle-risotto-3n17f.html": "Earthy forest mushrooms infused with truffle essence and finished with crème fraîche.",
            "pan-seared-sea-bass-m84gt.html": "Flaky pastry with sweet onions, goat cheese, and thyme butter glaze.",
            "dark-chocolate-souffle-qubru.html": "A delicate balance of rich cocoa and molten heart.",
        }
        old_desc = old_descs.get(src, "")
        
        # Replace dish name everywhere
        content = content.replace(old_name, name)
        if old_desc:
            content = content.replace(old_desc, desc)
        
        # Replace price - find the product price pattern
        old_prices = {
            "wild-mushroom-ravioli.html": "56.00",
            "wagyu-tenderloin-ctr0i.html": "56.00",
            "black-truffle-risotto-3n17f.html": "15.00",
            "pan-seared-sea-bass-m84gt.html": "45.00",
            "dark-chocolate-souffle-qubru.html": "56.00",
        }
        old_price = old_prices.get(src, "")
        if old_price:
            content = content.replace(f'$ {old_price} USD', f'$ {price} USD')
            content = content.replace(f'$&#160;{old_price}&#160;USD', f'$&#160;{price}&#160;USD')
            content = content.replace(f'"price": "{old_price}"', f'"price": "{price}"')
        
        # Replace ingredients
        old_ingredients = [
            "Fresh Burrata Cheese", "Basil Oil", "Microgreens",
            "Heirloom Tomatoes", "Balsamic Pearls", "Sea Salt &amp; Cracked Pepper",
            "Heirloom Tomatoes ", # with trailing space
        ]
        for i, ing in enumerate(ingredients):
            if i < len(old_ingredients):
                content = content.replace(old_ingredients[i], ing)
        
        # Update internal links to new page names
        content = content.replace('wild-mushroom-ravioli.html', 'couscous-chicken.html')
        content = content.replace('wagyu-tenderloin-ctr0i.html', 'couscous-lamb.html')
        content = content.replace('black-truffle-risotto-3n17f.html', 'caesar-salad.html')
        content = content.replace('pan-seared-sea-bass-m84gt.html', 'moroccan-salad.html')
        content = content.replace('dark-chocolate-souffle-qubru.html', 'lamb-tajine.html')
        
        # Update the slug references
        content = content.replace(f'data-wf-item-slug="{src.replace(".html","")}"', f'data-wf-item-slug="{dst.replace(".html","")}"')
        
        # Update the "Signature Dishes" section names in the related items
        content = content.replace('>Wagyu tenderloin<', '>Couscous Lamb<')
        content = content.replace('>Black truffle risotto<', '>Caesar Salad<')
        content = content.replace('>Pan-seared sea bass<', '>Moroccan Salad<')
        content = content.replace('>Wild mushroom ravioli<', '>Couscous Chicken<')
        content = content.replace('>Dark chocolate soufflé<', '>Lamb Tajine<')
        
        # Update signature dish descriptions in related items
        content = content.replace('Grilled to perfection, served with rosemary jus and roasted heirloom vegetables.', 'Fluffy couscous topped with slow-cooked lamb and aromatic Moroccan spices.')
        content = content.replace('Handmade pasta filled with forest mushrooms and ricotta, drizzled with sage butter.', 'Traditional Moroccan couscous served with tender chicken and seasonal vegetables.')
        content = content.replace('A delicate balance of rich cocoa and molten heart.', 'Slow cooked lamb with Moroccan spices, served in a traditional tajine.')
        
        # Update title tag
        content = content.replace(f'{old_name} - Webflow Ecommerce Website Template', f'{name} - ElFassi Moroccan Restaurant')
        
        write_file(dst_path, content)
        print(f"  Created: {dst} (from {src})")

# ============================================================
# 4. UPDATE INDEX.HTML (Homepage)
# ============================================================
def update_index():
    print("\n=== Updating index.html ===")
    fpath = os.path.join(BASE, "index.html")
    content = read_file(fpath)
    
    # Update signature dish names and descriptions
    content = content.replace('>Wild mushroom ravioli<', '>Couscous Chicken<')
    content = content.replace('>Wagyu tenderloin<', '>Couscous Lamb<')
    content = content.replace('>Dark chocolate soufflé<', '>Lamb Tajine<')
    content = content.replace('>Black truffle risotto<', '>Caesar Salad<')
    content = content.replace('>Pan-seared sea bass<', '>Moroccan Salad<')
    
    content = content.replace('Handmade pasta filled with forest mushrooms and ricotta, drizzled with sage butter.', 'Traditional Moroccan couscous served with tender chicken and seasonal vegetables.')
    content = content.replace('Grilled to perfection, served with rosemary jus and roasted heirloom vegetables.', 'Fluffy couscous topped with slow-cooked lamb and aromatic Moroccan spices.')
    content = content.replace('A delicate balance of rich cocoa and molten heart.', 'Slow cooked lamb with Moroccan spices, served in a traditional tajine.')
    
    # Update prices 
    content = content.replace('$&#160;56.00&#160;USD', '$&#160;20.00&#160;USD')
    content = content.replace('$&#160;45.00&#160;USD', '$&#160;11.00&#160;USD')
    content = content.replace('$&#160;15.00&#160;USD', '$&#160;5.00&#160;USD')
    
    # Update links to new pages
    content = content.replace('wild-mushroom-ravioli.html', 'couscous-chicken.html')
    content = content.replace('wagyu-tenderloin-ctr0i.html', 'couscous-lamb.html')
    content = content.replace('dark-chocolate-souffle-qubru.html', 'lamb-tajine.html')
    content = content.replace('black-truffle-risotto-3n17f.html', 'caesar-salad.html')
    content = content.replace('pan-seared-sea-bass-m84gt.html', 'moroccan-salad.html')
    
    # Update the culinary philosophy section
    content = content.replace('We believe fine dining is more than just food', 'We believe Moroccan dining is more than just food')
    content = content.replace("Crafted with Precision, Inspired by Nature's", "Crafted with Tradition, Inspired by Morocco")
    content = content.replace('innovation and tradition, local ingredients and global inspiration, elegance and simplicity', 'tradition and authenticity, fresh ingredients and Moroccan heritage, warmth and hospitality')
    
    # Update the CTA section
    content = content.replace("Prefer dining at home? Enjoy ElFassi's signature dishes delivered fresh to your door.", "Prefer dining at home? Enjoy ElFassi's authentic Moroccan dishes delivered fresh to your door.")
    
    # Update description in meta/schema
    content = content.replace('"description": "Your favorite spot for modern dining in the city"', '"description": "Authentic Moroccan Cuisine in Boynton Beach, FL"')
    
    write_file(fpath, content)
    print("  Updated index.html")

# ============================================================
# 5. UPDATE ALL REMAINING PAGES (footer links, etc.)
# ============================================================
def update_all_page_links():
    print("\n=== Updating links in all pages ===")
    all_html = []
    for f in os.listdir(BASE):
        if f.endswith('.html'):
            all_html.append(os.path.join(BASE, f))
    for f in os.listdir(PAGES):
        if f.endswith('.html'):
            all_html.append(os.path.join(PAGES, f))
    
    link_replacements = [
        ('wild-mushroom-ravioli.html', 'couscous-chicken.html'),
        ('wagyu-tenderloin-ctr0i.html', 'couscous-lamb.html'),
        ('black-truffle-risotto-3n17f.html', 'caesar-salad.html'),
        ('pan-seared-sea-bass-m84gt.html', 'moroccan-salad.html'),
        ('dark-chocolate-souffle-qubru.html', 'lamb-tajine.html'),
    ]
    
    for fpath in all_html:
        content = read_file(fpath)
        changed = False
        for old, new in link_replacements:
            if old in content:
                content = content.replace(old, new)
                changed = True
        if changed:
            write_file(fpath, content)
            print(f"  Updated links in: {os.path.basename(fpath)}")

# ============================================================
# 6. UPDATE ABOUT PAGE
# ============================================================
def update_about():
    print("\n=== Updating about.html ===")
    fpath = os.path.join(PAGES, "about.html")
    if not os.path.exists(fpath):
        print("  about.html not found, skipping")
        return
    content = read_file(fpath)
    
    # Update links
    content = content.replace('wild-mushroom-ravioli.html', 'couscous-chicken.html')
    content = content.replace('wagyu-tenderloin-ctr0i.html', 'couscous-lamb.html')
    content = content.replace('dark-chocolate-souffle-qubru.html', 'lamb-tajine.html')
    content = content.replace('black-truffle-risotto-3n17f.html', 'caesar-salad.html')
    content = content.replace('pan-seared-sea-bass-m84gt.html', 'moroccan-salad.html')
    
    write_file(fpath, content)
    print("  Updated about.html")

# ============================================================
# RUN ALL UPDATES
# ============================================================
if __name__ == "__main__":
    print("ElFassi Website Menu Update Script")
    print("=" * 50)
    
    update_contact_info()
    update_menu_page()
    create_product_pages()
    update_index()
    update_about()
    update_all_page_links()
    
    print("\n" + "=" * 50)
    print("ALL UPDATES COMPLETE!")
    print("Remember to hard-refresh (Ctrl+Shift+R) your browser.")
