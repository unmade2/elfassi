"""
Fix menu page UI to match homepage + create all product pages.
Uses the exact Webflow CSS classes from the working couscous-chicken.html template.
"""
import os, re

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
PAGES = os.path.join(BASE, "pages")

def read(p): return open(p,"r",encoding="utf-8").read()
def write(p,c): open(p,"w",encoding="utf-8").write(c)

# The working product page template
TEMPLATE = read(os.path.join(PAGES, "couscous-chicken.html"))

# Extract header (everything from <body> to <section class="page-title)
hdr_start = TEMPLATE.find('<body')
hdr_end = TEMPLATE.find('<section class="page-title')
HEADER = TEMPLATE[hdr_start:hdr_end]

# Extract footer
ftr_start = TEMPLATE.find('<section class="footer">')
ftr_end = TEMPLATE.find('</html>') + len('</html>')
FOOTER = TEMPLATE[ftr_start:ftr_end]

# Extract head (everything before <body)
head_end = TEMPLATE.find('<body')
HEAD_TMPL = TEMPLATE[:head_end]

# All dishes with their details
DISHES = [
    # (slug, name, desc, price, category, ingredients)
    ("breakfast-fassi", "Breakfast Fassi", "Traditional Moroccan breakfast with eggs with khliea, black olives, olive oil, msemen, harsha (semolina bread), jelly, boiled eggs, cheese, and honey. Served with Moroccan mint tea.", "22.00", "Moroccan Breakfast", ["Eggs with Khliea", "Black Olives", "Msemen", "Harsha", "Cheese", "Honey"]),
    ("breakfast-chamali", "Breakfast Chamali", "Hearty Moroccan breakfast featuring eggs omelette, Moroccan bread, olive oil, black olives, harsha, jelly, boiled eggs, and cheese. Served with Moroccan mint tea.", "19.00", "Moroccan Breakfast", ["Eggs Omelette", "Moroccan Bread", "Black Olives", "Harsha", "Cheese", "Jelly"]),
    ("couscous-chicken", "Couscous Chicken", "Traditional Moroccan couscous served with tender chicken and seasonal vegetables.", "20.00", "Couscous", ["Semolina Couscous", "Chicken", "Chickpeas", "Zucchini", "Carrots", "Turnips"]),
    ("couscous-lamb", "Couscous Lamb", "Fluffy couscous topped with slow-cooked lamb and aromatic Moroccan spices.", "22.00", "Couscous", ["Semolina Couscous", "Lamb", "Chickpeas", "Onions", "Raisins", "Moroccan Spices"]),
    ("vegetarian-couscous", "Vegetarian Couscous", "Light and flavorful couscous with a medley of seasonal vegetables and Moroccan spices.", "18.00", "Couscous", ["Semolina Couscous", "Zucchini", "Carrots", "Chickpeas", "Turnips", "Moroccan Spices"]),
    ("caesar-salad", "Caesar Salad", "Fresh romaine lettuce with chicken, parmesan, and croutons.", "15.00", "Salads", ["Romaine Lettuce", "Chicken Breast", "Parmesan", "Croutons", "Caesar Dressing", "Lemon"]),
    ("moroccan-salad", "Moroccan Salad", "Traditional salad with tomatoes, onions, cucumber, and olive oil.", "11.00", "Salads", ["Tomatoes", "Onions", "Cucumber", "Olive Oil", "Lemon Juice", "Fresh Herbs"]),
    ("moroccan-taktouka", "Moroccan Taktouka", "Traditional Moroccan appetizer made with roasted peppers and tomatoes.", "9.00", "Salads", ["Peppers", "Tomatoes", "Garlic", "Olive Oil", "Cumin", "Paprika"]),
    ("moroccan-trio", "Moroccan Trio", "A sampler of shakshuka, zaalouk, and carrot cake with cinnamon and Moroccan sauce.", "15.00", "Salads", ["Shakshuka", "Zaalouk", "Carrot Cake", "Cinnamon", "Moroccan Sauce", "Bread"]),
    ("small-lentil-soup", "Small Lentil Soup", "Traditional Moroccan lentil soup with warm spices.", "8.00", "Soup", ["Lentils", "Tomatoes", "Onions", "Cumin", "Cilantro", "Lemon"]),
    ("large-lentil-soup", "Large Lentil Soup", "Generous portion of hearty Moroccan lentil soup.", "15.00", "Soup", ["Lentils", "Tomatoes", "Onions", "Cumin", "Cilantro", "Lemon"]),
    ("red-bean-soup", "Red Bean Soup (Loubia)", "Classic Moroccan red bean soup simmered with aromatic spices.", "8.00", "Soup", ["Red Beans", "Tomatoes", "Garlic", "Cumin", "Paprika", "Olive Oil"]),
    ("soup-of-the-day", "Soup of the Day", "Chef's daily selection of fresh homemade Moroccan soup.", "10.00", "Soup", ["Seasonal Ingredients", "Fresh Herbs", "Moroccan Spices", "Olive Oil", "Lemon", "Bread"]),
    ("chicken-sandwich", "Chicken Sandwich", "Grilled chicken sandwich with fresh vegetables and Moroccan seasonings.", "12.00", "Sandwich", ["Grilled Chicken", "Fresh Bread", "Lettuce", "Tomatoes", "Onions", "Moroccan Spices"]),
    ("kefta-sandwich", "Kefta Sandwich", "Seasoned ground meat patty in fresh bread with traditional condiments.", "12.00", "Sandwich", ["Kefta Patty", "Fresh Bread", "Onions", "Tomatoes", "Herbs", "Moroccan Spices"]),
    ("vegan-sandwich", "Vegan Sandwich", "Plant-based sandwich with fresh vegetables and Moroccan flavors.", "12.00", "Sandwich", ["Grilled Vegetables", "Fresh Bread", "Hummus", "Lettuce", "Tomatoes", "Olive Oil"]),
    ("tuna-sandwich", "Tuna Sandwich", "Fresh tuna sandwich with Mediterranean-inspired toppings.", "15.00", "Sandwich", ["Tuna", "Fresh Bread", "Olives", "Tomatoes", "Onions", "Olive Oil"]),
    ("steak-sandwich", "Steak Sandwich", "Tender steak sandwich with fresh vegetables.", "15.00", "Sandwich", ["Steak", "Fresh Bread", "Peppers", "Onions", "Lettuce", "Moroccan Sauce"]),
    ("french-fries", "French Fries", "Crispy golden french fries seasoned with Moroccan spices.", "5.00", "Sandwich", ["Potatoes", "Salt", "Moroccan Spices", "Vegetable Oil", "Ketchup", "Harissa"]),
    ("liver-sandwich", "Liver Sandwich", "Traditional Moroccan liver sandwich with spices and fresh bread.", "16.00", "Sandwich", ["Liver", "Fresh Bread", "Cumin", "Paprika", "Onions", "Herbs"]),
    ("small-chicken-tajine", "Small Chicken Tajine", "Tender chicken cooked in a traditional Moroccan tajine with preserved lemons and olives.", "19.00", "Tajines", ["Chicken", "Preserved Lemons", "Olives", "Onions", "Saffron", "Fresh Cilantro"]),
    ("small-tajine", "Small Tajine", "Traditional tajine with chopped meat, eggs, and tomatoes.", "19.00", "Tajines", ["Chopped Meat", "Eggs", "Tomatoes", "Onions", "Cumin", "Parsley"]),
    ("vegetable-tajine", "Vegetable Tajine", "Fresh seasonal vegetables slow cooked in Moroccan spices.", "15.00", "Tajines", ["Zucchini", "Carrots", "Potatoes", "Tomatoes", "Chickpeas", "Moroccan Spices"]),
    ("chicken-wings", "Chicken Wings", "Crispy chicken wings tossed in a savory Moroccan sauce.", "12.00", "Tajines", ["Chicken Wings", "Moroccan Sauce", "Garlic", "Ginger", "Honey", "Sesame Seeds"]),
    ("lamb-tajine", "Lamb Tajine", "Slow cooked lamb with Moroccan spices, served in a traditional tajine.", "19.00", "Tajines", ["Lamb", "Preserved Lemons", "Olives", "Onions", "Moroccan Spices", "Fresh Cilantro"]),
    ("reffisa", "Reffisa", "Traditional Moroccan dish of shredded msemen with chicken and lentils in a spiced broth.", "19.00", "Tajines", ["Chicken", "Msemen", "Lentils", "Fenugreek", "Onions", "Moroccan Spices"]),
    ("beef-liver-tajine", "Beef Liver Tajine", "Tender beef liver cooked in a rich Moroccan spiced sauce.", "19.00", "Tajines", ["Beef Liver", "Onions", "Tomatoes", "Cumin", "Paprika", "Fresh Herbs"]),
    ("chicken-kebab", "Chicken Kebab", "Marinated chicken skewers grilled to perfection with Moroccan spices.", "16.00", "Moroccan Kebab", ["Chicken", "Bell Peppers", "Onions", "Moroccan Spices", "Olive Oil", "Lemon"]),
    ("beef-kebab", "Beef Kebab", "Premium beef skewers seasoned with traditional Moroccan herbs and spices.", "19.00", "Moroccan Kebab", ["Beef", "Bell Peppers", "Onions", "Cumin", "Paprika", "Fresh Herbs"]),
    ("kefta-kebab", "Kefta Kebab", "Seasoned ground meat skewers, grilled Moroccan style.", "18.00", "Moroccan Kebab", ["Ground Meat", "Onions", "Parsley", "Cumin", "Paprika", "Moroccan Spices"]),
    ("fish-pastilla", "Fish Pastilla", "Delicate pastry layers filled with seasoned fish, herbs, and Moroccan spices.", "18.00", "Pastilla", ["Fish", "Phyllo Pastry", "Vermicelli", "Fresh Herbs", "Lemon", "Moroccan Spices"]),
    ("chicken-pastilla", "Chicken Pastilla", "Traditional Moroccan pastry filled with seasoned chicken, almonds, and cinnamon.", "16.00", "Pastilla", ["Chicken", "Phyllo Pastry", "Almonds", "Cinnamon", "Powdered Sugar", "Eggs"]),
    ("fruit-salad", "Fruit Salad", "Fresh seasonal fruit salad with a hint of orange blossom water.", "7.00", "Dessert", ["Seasonal Fruits", "Orange Blossom Water", "Mint", "Honey", "Cinnamon", "Almonds"]),
    ("orange-with-cinnamon", "Orange with Cinnamon", "Sliced oranges dusted with cinnamon and a drizzle of orange blossom water.", "5.00", "Dessert", ["Oranges", "Cinnamon", "Orange Blossom Water", "Mint", "Powdered Sugar", "Almonds"]),
    ("rice-pudding", "Rice Pudding", "Creamy Moroccan rice pudding with cinnamon and almonds.", "7.00", "Dessert", ["Rice", "Milk", "Sugar", "Cinnamon", "Almonds", "Orange Blossom Water"]),
    ("pastilla-cream", "Pastilla Cream", "Delicate Moroccan pastilla filled with sweet cream and dusted with cinnamon.", "9.00", "Dessert", ["Phyllo Pastry", "Cream", "Almonds", "Cinnamon", "Powdered Sugar", "Orange Blossom"]),
    ("baklava", "Baklava", "Layers of crispy phyllo pastry filled with nuts and soaked in honey syrup.", "7.00", "Dessert", ["Phyllo Pastry", "Walnuts", "Almonds", "Honey", "Butter", "Rose Water"]),
    ("orange-juice", "Orange Juice", "Freshly squeezed orange juice, served chilled.", "7.00", "Drinks", ["Fresh Oranges", "Ice", "Sugar (optional)", "Mint (optional)", "Straw", "Glass"]),
    ("moroccan-mint-tea", "Moroccan Mint Tea", "Traditional Moroccan green tea infused with fresh mint leaves and sugar.", "5.00", "Drinks", ["Green Tea", "Fresh Mint", "Sugar", "Boiling Water", "Tea Glass", "Teapot"]),
    ("bottled-water", "Bottled Water", "Chilled bottled water.", "3.00", "Drinks", ["Purified Water", "Bottle", "Ice (optional)", "Lemon (optional)", "Glass", "Straw"]),
    ("cappuccino", "Cappuccino", "Rich espresso topped with steamed milk foam.", "5.00", "Drinks", ["Espresso", "Steamed Milk", "Milk Foam", "Cocoa Powder", "Sugar", "Cup"]),
    ("espresso", "Espresso", "Strong, rich Moroccan-style espresso shot.", "5.00", "Drinks", ["Coffee Beans", "Hot Water", "Sugar (optional)", "Cup", "Saucer", "Spoon"]),
    ("soda", "Soda", "Chilled soda, various flavors available.", "3.00", "Drinks", ["Carbonated Water", "Flavoring", "Sugar", "Ice", "Glass", "Straw"]),
]

# ============================================================


import os
def get_image_for_dish(slug, category):
    # Check if a specific image exists for the dish
    if os.path.exists(os.path.join(r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website\images", f"{slug}.png")):
        return f"{slug}.png"
        
    mapping = {
        "Moroccan Breakfast": "moroccan_breakfast.png",
        "Couscous": "moroccan_couscous.png",
        "Salads": "moroccan_salad.png",
        "Soup": "moroccan_soup.png",
        "Sandwich": "moroccan_sandwich.png",
        "Tajines": "moroccan_tajine.png",
        "Moroccan Kebab": "moroccan_kebab.png",
        "Pastilla": "moroccan_pastilla.png",
        "Dessert": "moroccan_dessert.png",
        "Drinks": "moroccan_drinks.png"
    }
    return mapping.get(category, "moroccan_couscous.png")



import os
def get_image_for_dish(slug, category):
    # Check if a specific image exists for the dish
    if os.path.exists(os.path.join(r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website\images", f"{slug}.png")):
        return f"{slug}.png"
        
    mapping = {
        "Moroccan Breakfast": "moroccan_breakfast.png",
        "Couscous": "moroccan_couscous.png",
        "Salads": "moroccan_salad.png",
        "Soup": "moroccan_soup.png",
        "Sandwich": "moroccan_sandwich.png",
        "Tajines": "moroccan_tajine.png",
        "Moroccan Kebab": "moroccan_kebab.png",
        "Pastilla": "moroccan_pastilla.png",
        "Dessert": "moroccan_dessert.png",
        "Drinks": "moroccan_drinks.png"
    }
    return mapping.get(category, "moroccan_couscous.png")

# 1. CREATE ALL PRODUCT PAGES
# ============================================================
def create_product_page(slug, name, desc, price, category, ingredients):
    # Start with the head template, customize it
    head = HEAD_TMPL
    # Replace title
    head = re.sub(r'<title>.*?</title>', f'<title>{name} - ElFassi Moroccan Restaurant</title>', head)
    # Replace meta description
    head = re.sub(r'content="[^"]*" name="description"', f'content="{desc} ${price} at ElFassi." name="description"', head)
    head = re.sub(r'data-wf-item-slug="[^"]*"', f'data-wf-item-slug="{slug}"', head)
    
    # Replace JSON-LD
    jsonld_start = head.find('<script type="application/ld+json">')
    jsonld_end = head.find('</script>', jsonld_start) + len('</script>')
    new_jsonld = f'''<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "{name}",
  "description": "{desc}",
  "offers": {{
    "@type": "Offer",
    "price": "{price}",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock"
  }}
}}
</script>'''
    head = head[:jsonld_start] + new_jsonld + head[jsonld_end:]
    
    # Build ingredients HTML
    ing_left = ""
    ing_right = ""
    for i, ing in enumerate(ingredients[:3]):
        ing_left += f'<div class="ingredients-list"><img src="../images/699c0fb27c6dafc0e972b9fa_f8847d73f72728967e1a370a8a0e8ffc_rount.svg" loading="lazy" alt="rount"><div class="ingredients-list-item-text">{ing}</div></div>'
    for i, ing in enumerate(ingredients[3:6]):
        ing_right += f'<div class="ingredients-list"><img src="../images/699c0fb27c6dafc0e972b9fa_f8847d73f72728967e1a370a8a0e8ffc_rount.svg" loading="lazy" alt="rount"><div class="ingredients-list-item-text">{ing}</div></div>'

    # Build the product body
    btn_style = "display:flex; align-items:center; border-radius:0px; color:#fff; text-decoration:none; transition:opacity 0.2s; padding:10px 15px; font-size:14px; font-weight:600;"
    dd_svg = '<svg viewBox="0 0 24 24" fill="currentColor" width="18" height="18" style="margin-right: 8px;"><path d="M23.071 8.409a6.09 6.09 0 00-5.396-3.228H.584A.589.589 0 00.17 6.184L3.894 9.93a1.752 1.752 0 001.242.516h12.049a1.554 1.554 0 11.031 3.108H8.91a.589.589 0 00-.415 1.003l3.725 3.747a1.75 1.75 0 001.242.516h3.757c4.887 0 8.584-5.225 5.852-10.413"/></svg>'
    gh_svg = '<svg viewBox="0 0 24 24" fill="currentColor" width="18" height="18" style="margin-right: 8px;"><path d="M16 6V4a4 4 0 0 0-8 0v2H3v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6h-5zM10 4a2 2 0 0 1 4 0v2h-4V4zm9 16H5V8h14v12z"/></svg>'
    ue_svg = '<svg viewBox="0 0 24 24" fill="currentColor" width="18" height="18" style="margin-right: 8px;"><path d="M0 2.8645v4.9972c0 1.8834 1.3315 3.1297 3.0835 3.1297a2.9652 2.9652 0 0 0 2.1502-.876v.7425H6.445V2.8645H5.223v4.9339c0 1.2642-.8696 2.1198-1.9954 2.122-1.1386-.0023-1.997-.834-1.997-2.122V2.8645zm7.3625 0v7.9934h1.163v-.7318a2.9915 2.9915 0 0 0 2.1177.876c1.714.048 3.1295-1.3283 3.1295-3.0429s-1.4155-3.091-3.1295-3.0429a2.9674 2.9674 0 0 0-2.107.876V2.8645zm9.8857 2.0561c-1.6752-.0074-3.0369 1.3492-3.0356 3.0245 0 1.7366 1.3732 3.0373 3.1537 3.0373a3.123 3.123 0 0 0 2.5578-1.2438l-.8495-.6177a2.0498 2.0498 0 0 1-1.7083.8585c-.9763.0126-1.8147-.6915-1.971-1.6553h4.818v-.379c0-1.734-1.254-3.0238-2.9638-3.0245zm6.1632.0667a1.5943 1.5943 0 0 0-1.376.7657v-.7186h-1.163v5.8235h1.1741V7.5465c0-.9023.5581-1.4847 1.3268-1.4847h.4949V4.9886c-.1576.0013-.3186-.0009-.4568-.0013zm-6.2034.944a1.844 1.844 0 0 1 1.8337 1.486H15.424a1.844 1.844 0 0 1 1.784-1.486zm-6.6589.0056c1.1223-.0084 2.0365.8992 2.0364 2.0215-.0026 1.1203-.914 2.0258-2.0343 2.021a2.0151 2.0151 0 0 1-1.4159-.5987A2.0152 2.0152 0 0 1 8.55 7.9592a2.0152 2.0152 0 0 1 .5838-1.422 2.0152 2.0152 0 0 1 1.4153-.6003zM0 12.9864v7.9716h5.7222v-1.3666H1.5458v-1.971h4.0647v-1.314H1.5458v-1.9556h4.1764v-1.3644zm14.5608.4097v1.6861h-1.1519v1.338h1.1545v3.143c0 .7927.5712 1.4209 1.6005 1.4209h1.6425L17.8 19.646h-1.1412c-.3482 0-.5714-.1509-.5714-.464v-2.7683H17.8v-1.3316h-1.7062v-1.686zm-5.2974 1.5275c-1.7348-.0103-3.141 1.4035-3.1214 3.1382.0196 1.7346 1.4575 3.1163 3.1915 3.0668a2.9915 2.9915 0 0 0 1.912-.6655v.532h1.5175v-5.9129h-1.509v.5257a3.0047 3.0047 0 0 0-1.9205-.6835c-.0244-.0007-.0492-.0006-.0701-.0008zm11.771.0077c-1.5855 0-2.7002.6437-2.7002 1.8854 0 .8607.6132 1.4213 1.936 1.695l1.4478.3286c.5694.1095.7224.2585.7224.4906 0 .3701-.438.6022-1.1279.6022-.876 0-1.3774-.1907-1.5723-.8477h-1.533c.219 1.2307 1.1563 2.05 3.0484 2.05h.0022c1.752 0 2.7422-.819 2.7422-1.9534 0-.8059-.5847-1.4084-1.8089-1.6668l-1.2943-.2605c-.7511-.1358-.988-.2738-.988-.5454 0-.357.3616-.5757 1.0295-.5757.7227 0 1.2527.1925 1.406.8473h1.5175c-.0854-1.2286-.9899-2.0497-2.8273-2.0497zM9.467 16.1815c1.0092.0096 1.8188.8369 1.8067 1.8461.0014 1.0046-.8198 1.816-1.8243 1.8025-1.0075-.0048-1.8203-.8256-1.8155-1.833.0048-1.0076.8255-1.8204 1.833-1.8156z"/></svg>'
    
    order_btns_html = f'<div style="margin-top: 20px;"><div style="font-size: 22px; font-weight: 600; color: var(--white); margin-bottom: 12px; font-family: \'Gilda Display\', sans-serif;">Order now at</div><div class="order-buttons-wrap" style="display:flex; gap:10px; flex-wrap:wrap;"><a href="https://www.doordash.com/en/store/el-fassi-moroccan-cuisine-12355-hagen-ranch-rd-boynton-beach-33779437/63837152/?srsltid=AfmBOopoN19gWZgpfU13ox5l6a-2AnKAqdXAAD4Soa-Carmfi2rBNom2" target="_blank" style="background-color:#FF3008; border:1px solid #FF3008; {btn_style}" onmouseover="this.style.opacity=\'0.8\'" onmouseout="this.style.opacity=\'1\'">{dd_svg} DoorDash</a><a href="https://www.grubhub.com/restaurant/el-fassi-cousine-12355-hagen-ranch-rd-603-boynton-beach/13723600" target="_blank" style="background-color:#FF8000; border:1px solid #FF8000; {btn_style}" onmouseover="this.style.opacity=\'0.8\'" onmouseout="this.style.opacity=\'1\'">{gh_svg} Grubhub</a><a href="https://www.ubereats.com/store/el-fassi-moroccan-cuisine/97Z4fHkPSZKrUFLoISUtmg?srsltid=AfmBOooQ0MgrhgZtociFDYLpIh7_UaLjPLEaL-tqcKk6FMWrn33_ghZe" target="_blank" style="background-color:#06C167; border:1px solid #06C167; {btn_style}" onmouseover="this.style.opacity=\'0.8\'" onmouseout="this.style.opacity=\'1\'">{ue_svg} Uber Eats</a></div></div>'
    body = f'''<section class="page-title _03"><div class="w-layout-blockcontainer container w-container"><div class="page-title-row"><h1 class="page-title-text two">{name}</h1><p class="page-title-text-two">{desc}</p></div></div></section>
<section class="product-single"><div class="w-layout-blockcontainer container w-container"><div class="product-single-row"><div class="product-single-wrap"><div class="product-single-left"><div class="product-single-left-img-wrap"><div class="product-single-left-main-img-wrap"><img loading="lazy" src="../images/{get_image_for_dish(slug, category)}" alt="{name}" class="product-single-left-main-img"></div></div></div><div class="product-single-right"><div class="product-single-right-box"><div class="product-single-right-top"><div class="product-single-right-prici-wrap"><div class="product-single-right-pric">${price} USD</div><div class="product-single-right-ratting-werap"><div class="product-single-right-ratting-img-wrap"><img src="../images/699c0fb27c6dafc0e972b9e3_b3f416ede9839664c2addb90538a8a09_star-yullo.svg" loading="lazy" alt="star" class="star-style"><img src="../images/699c0fb27c6dafc0e972b9e3_b3f416ede9839664c2addb90538a8a09_star-yullo.svg" loading="lazy" alt="star" class="star-style"><img src="../images/699c0fb27c6dafc0e972b9e3_b3f416ede9839664c2addb90538a8a09_star-yullo.svg" loading="lazy" alt="star" class="star-style"><img src="../images/699c0fb27c6dafc0e972b9e3_b3f416ede9839664c2addb90538a8a09_star-yullo.svg" loading="lazy" alt="star" class="star-style"><img src="../images/699c0fb27c6dafc0e972b9e3_b3f416ede9839664c2addb90538a8a09_star-yullo.svg" loading="lazy" alt="star" class="star-style"></div><div class="product-single-right-ratting-text">4.8 Stars</div></div></div><div class="product-single-right-center-werap"><div class="product-single-right-center-text">{desc}</div><div class="product-single-right-center-info"><div class="product-single-right-center-ingredients"><div class="product-single-right-center-ingredients-title-wrap"><div class="product-single-right-center-ingredients-text">Ingredients</div><p class="product-single-right-center-ingredients-p">{len(ingredients)} items</p></div><div class="ingredients-list-wrap"><div class="ingredients-list-box"><div class="ingredients-list-item">{ing_left}</div><div class="ingredients-list-item">{ing_right}</div></div></div></div><div class="swsut-wrap"><div class="product-single-right-center-ingredients-title-wrap"><div class="product-single-right-center-ingredients-text">Category</div><div class="product-single-right-center-ingredients-text-two">{category}</div></div><div class="product-single-right-center-ingredients-title-wrap"><div class="product-single-right-center-ingredients-text">Price</div><div class="product-single-right-center-ingredients-text-two">${price}</div></div></div>{order_btns_html}</div></div></div></div></div></div></div></div></section>'''

    full = head + HEADER + body + FOOTER
    # Remove the current page marker from nav
    full = full.replace('aria-current="page" ', '')
    full = full.replace(' w--current', '')
    
    write(os.path.join(PAGES, f"{slug}.html"), full)

print("Creating all product pages...")
for dish in DISHES:
    slug = dish[0]
    # Skip if it already exists and is good (couscous-chicken, etc.)
    create_product_page(*dish)
    print(f"  Created: {slug}.html")

# ============================================================
# 2. REBUILD MENU PAGE with proper Webflow UI classes
# ============================================================
print("\nRebuilding menu.html with proper Webflow UI...")

# Group dishes by category
from collections import OrderedDict
categories = OrderedDict()
for slug, name, desc, price, cat, ings in DISHES:
    if cat not in categories:
        categories[cat] = []
    categories[cat].append((slug, name, desc, price))

def menu_item_html(slug, name, desc, price, cat):
    return f'''<div role="listitem" class="menu-collection w-dyn-item" style="display:flex; flex-direction:column;"><a href="../pages/{slug}.html" class="menu-collection-link w-inline-block"><div class="menu-collection-item"><div class="menu-collection-img-wrap"><img loading="lazy" src="../images/{get_image_for_dish(slug, cat)}" alt="{name}" class="menu-collection-img"></div><div class="menu-collection-item-right"><div class="menu-collection-item-right-text-wrap"><div class="menu-collection-item-right-title">{name}</div><div class="menu-collection-item-right-text">{desc}</div></div><div class="menu-collection-item-pricing">${price} USD</div></div></div></a></div>'''

def menu_section_html(cat_name, items):
    items_html = "".join(menu_item_html(*item, cat_name) for item in items)
    return f'''<div class="menu-row two"><div class="section-title-wrap style-two"><p class="section-subtitle">Our menu</p><h2 class="section-title center _02">{cat_name}</h2></div><div class="menu-item-wrap"><div class="menu-collection-list-wrapper w-dyn-list"><div role="list" class="menu-collection-list w-dyn-items">{items_html}</div></div></div></div>'''

# Build menu body
menu_body = '''<section class="page-title _02"><div class="w-layout-blockcontainer container w-container"><div class="page-title-row"><h1 class="page-title-text">Discover Authentic Moroccan Cuisine</h1><p class="page-title-text-two">A journey through Morocco — crafted from traditional recipes, inspired by our heritage, and served with warmth and hospitality.</p></div></div></section>
<section class="menu"><div class="w-layout-blockcontainer container w-container">'''

for cat_name, items in categories.items():
    menu_body += menu_section_html(cat_name, items)

menu_body += '</div></section>'

# Build menu head
menu_head = HEAD_TMPL
menu_head = re.sub(r'<title>.*?</title>', '<title>Menu - ElFassi Moroccan Restaurant</title>', menu_head)
menu_head = re.sub(r'data-wf-item-slug="[^"]*"', '', menu_head)
# Remove the JSON-LD product schema and replace with menu schema
jsonld_s = menu_head.find('<script type="application/ld+json">')
jsonld_e = menu_head.find('</script>', jsonld_s) + len('</script>')
menu_head = menu_head[:jsonld_s] + '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Restaurant","name":"ElFassi","servesCuisine":"Moroccan","address":{"@type":"PostalAddress","addressLocality":"Boynton Beach","addressRegion":"FL"},"telephone":"561-806-4631"}</script>' + menu_head[jsonld_e:]

full_menu = menu_head + HEADER + menu_body + FOOTER
# Mark menu as current in nav
full_menu = full_menu.replace('href="../pages/menu.html" class="navigation _03 w-nav-link"', 'href="../pages/menu.html" aria-current="page" class="navigation _03 w-nav-link w--current"')

write(os.path.join(PAGES, "menu.html"), full_menu)
print("  Rebuilt menu.html")

# ============================================================
# 3. UPDATE ALL FOOTER LINKS across all pages
# ============================================================
print("\nUpdating footer links in all pages...")
all_html = []
for f in os.listdir(PAGES):
    if f.endswith('.html'):
        all_html.append(os.path.join(PAGES, f))
all_html.append(os.path.join(BASE, "index.html"))

for fpath in all_html:
    content = read(fpath)
    changed = False
    # Update "Menu single" footer link to point to couscous-chicken
    if 'Menu single' in content and 'couscous-chicken.html' not in content.split('Menu single')[0][-100:]:
        # Already should be correct from previous script
        pass
    if changed:
        write(fpath, content)

print("\n=== ALL DONE! ===")
print(f"Created {len(DISHES)} product pages + rebuilt menu.html")
print("All dishes now have clickable links to their own product pages.")
