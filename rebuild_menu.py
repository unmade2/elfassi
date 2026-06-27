"""Rebuild menu.html by taking the head from current (broken) file and body from the original template."""
import os

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"

# Read the original wild-mushroom page as a reference for header/footer structure
ref = open(os.path.join(BASE, "pages", "couscous-chicken.html"), "r", encoding="utf-8").read()

# Extract head section from current broken menu.html
menu = open(os.path.join(BASE, "pages", "menu.html"), "r", encoding="utf-8").read()
head_end = menu.find("</script>") + len("</script>")
# Get the currency settings script too
curr_start = menu.find('<script type="text/javascript">window.__WEBFLOW_CURRENCY_SETTINGS')
if curr_start > 0:
    curr_end = menu.find("</script>", curr_start) + len("</script>")
    head_part = menu[:head_end]  # up to end of LD+JSON
    currency_part = menu[curr_start:curr_end]
else:
    head_part = menu[:head_end]
    currency_part = ""

# Get the header nav from the reference page (between <body> and first <section class="page-title">)
body_start = ref.find('<body')
header_end = ref.find('<section class="page-title')
header_section = ref[body_start:header_end]

# Get footer from reference
footer_start = ref.find('<section class="footer">')
footer_end = ref.find('</html>') + len('</html>')
footer_section = ref[footer_start:footer_end]

# Now build the menu body with Moroccan items
menu_body = """<section class="page-title _02"><div class="w-layout-blockcontainer container w-container"><div class="page-title-row"><h1 data-w-id="69cc60e6-c4a8-a1a2-a80a-d9c260ec9b3c" style="opacity: 1;" class="page-title-text">Discover Authentic Moroccan Cuisine</h1><p data-w-id="ec70a523-2fb2-39a6-f33d-b661ddfbbc0d" style="opacity: 1;" class="page-title-text-two">A journey through Morocco — crafted from traditional recipes, inspired by our heritage, and served with warmth and hospitality.</p></div></div></section>
<section class="menu"><div class="w-layout-blockcontainer container w-container">"""

def menu_item(name, desc, price, link="#"):
    return f"""<div role="listitem" class="menu-collection w-dyn-item"><a href="{link}" class="menu-collection-link w-inline-block"><div class="menu-collection-item"><div class="menu-collection-img-wrap"><img loading="lazy" src="../images/699eb675fe2588dce3fb4105_prodect-1.avif" alt="{name}" class="menu-collection-img"></div><div class="menu-collection-item-right"><div class="menu-collection-item-right-text-wrap"><div class="menu-collection-item-right-title">{name}</div><div class="menu-collection-item-right-text">{desc}</div></div><div class="menu-collection-item-pricing">${price} USD</div></div></div></a></div>"""

def menu_section(title, items_html):
    return f"""<div class="menu-row two"><div class="section-title-wrap style-two"><p class="section-subtitle">Our menu</p><h2 class="section-title center _02">{title}</h2></div><div class="menu-item-wrap"><div class="menu-collection-list-wrapper w-dyn-list"><div role="list" class="menu-collection-list w-dyn-items">{items_html}</div></div></div></div>"""

# Category 1: Moroccan Breakfast & Couscous
items1 = ""
items1 += menu_item("Breakfast Fassi", "Eggs with khliea, black olives, olive oil, msemen, harsha, jelly, boiled eggs, cheese, honey. Includes Moroccan mint tea.", "22.00", "../pages/couscous-chicken.html")
items1 += menu_item("Breakfast Chamali", "Eggs omelette, Moroccan bread, olive oil, black olives, harsha, jelly, boiled eggs, cheese. Includes Moroccan mint tea.", "19.00")
items1 += menu_item("Couscous Chicken", "Traditional Moroccan couscous served with tender chicken and seasonal vegetables.", "20.00", "../pages/couscous-chicken.html")
items1 += menu_item("Couscous Lamb", "Fluffy couscous topped with slow-cooked lamb and aromatic Moroccan spices.", "22.00", "../pages/couscous-lamb.html")

# Category 2: Salads & Soups
items2 = ""
items2 += menu_item("Caesar Salad", "Chicken, parmesan, croutons.", "15.00", "../pages/caesar-salad.html")
items2 += menu_item("Moroccan Salad", "Tomatoes, onions, cucumber, olive oil.", "11.00", "../pages/moroccan-salad.html")
items2 += menu_item("Moroccan Taktouka", "Peppers and tomatoes, traditional Moroccan appetizer.", "9.00")
items2 += menu_item("Moroccan Trio", "Shakshuka, zaalouk, carrot cake with cinnamon and Moroccan sauce.", "15.00")

# Category 3: Soups & Sandwiches
items3 = ""
items3 += menu_item("Small Lentil Soup", "Traditional Moroccan lentil soup.", "8.00")
items3 += menu_item("Large Lentil Soup", "Generous portion of hearty Moroccan lentil soup.", "15.00")
items3 += menu_item("Red Bean Soup (Loubia)", "Classic Moroccan red bean soup.", "8.00")
items3 += menu_item("Chicken Sandwich", "Grilled chicken sandwich with fresh vegetables.", "12.00")

# Category 4: Tajines
items4 = ""
items4 += menu_item("Small Chicken Tajine", "Tender chicken in traditional Moroccan tajine with preserved lemons and olives.", "19.00")
items4 += menu_item("Lamb Tajine", "Slow cooked lamb with Moroccan spices, served in a traditional tajine.", "19.00", "../pages/lamb-tajine.html")
items4 += menu_item("Vegetable Tajine", "Fresh seasonal vegetables slow cooked in Moroccan spices.", "15.00")
items4 += menu_item("Chicken Wings", "Crispy chicken wings with Moroccan sauce.", "12.00")

# Category 5: Kebabs & Pastilla
items5 = ""
items5 += menu_item("Chicken Kebab", "Marinated chicken skewers grilled to perfection.", "16.00")
items5 += menu_item("Beef Kebab", "Premium beef skewers with traditional Moroccan spices.", "19.00")
items5 += menu_item("Kefta Kebab", "Seasoned ground meat skewers, Moroccan style.", "18.00")
items5 += menu_item("Chicken Pastilla", "Traditional Moroccan pastry filled with seasoned chicken.", "16.00")

# Category 6: Desserts & Drinks
items6 = ""
items6 += menu_item("Baklava", "Layers of crispy phyllo pastry filled with nuts and honey syrup.", "7.00")
items6 += menu_item("Pastilla Cream", "Delicate Moroccan pastilla filled with sweet cream and cinnamon.", "9.00")
items6 += menu_item("Moroccan Mint Tea", "Traditional green tea with fresh mint leaves and sugar.", "5.00")
items6 += menu_item("Orange Juice", "Freshly squeezed orange juice, served chilled.", "7.00")

menu_body += menu_section("Moroccan Breakfast &amp; Couscous", items1)
menu_body += menu_section("Salads &amp; Appetizers", items2)
menu_body += menu_section("Soups &amp; Sandwiches", items3)
menu_body += menu_section("Tajines", items4)
menu_body += menu_section("Kebabs &amp; Pastilla", items5)
menu_body += menu_section("Desserts &amp; Drinks", items6)
menu_body += "</div></section>"

# Reconstruct the full page
# We need the proper head with closing tags
full_head = head_part
if currency_part:
    full_head += currency_part
full_head += '<style></style></head>'

full_page = full_head + header_section + menu_body + footer_section

# Fix nav to mark menu as current
full_page = full_page.replace('href="../pages/menu.html" class="navigation _03 w-nav-link"', 'href="../pages/menu.html" aria-current="page" class="navigation _03 w-nav-link w--current"')

with open(os.path.join(BASE, "pages", "menu.html"), "w", encoding="utf-8") as f:
    f.write(full_page)

print("menu.html rebuilt successfully!")
print("File size:", os.path.getsize(os.path.join(BASE, "pages", "menu.html")))
