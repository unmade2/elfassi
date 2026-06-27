import os
import shutil
import glob
import re

base_dir = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
brain_dir = r"C:\Users\unmad\.gemini\antigravity\brain\3c388648-4a7a-4247-b27e-5466cfdf76cc"
images_dir = os.path.join(base_dir, "images")

# The specific files I generated:
images = {
    "moroccan_breakfast": "moroccan_breakfast_1778001502715.png",
    "moroccan_couscous": "moroccan_couscous_1778001518991.png",
    "moroccan_salad": "moroccan_salad_1778001533207.png",
    "moroccan_soup": "moroccan_soup_1778001546945.png",
    "moroccan_sandwich": "moroccan_sandwich_1778001561516.png",
    "moroccan_tajine": "moroccan_tajine_1778001575501.png",
    "moroccan_kebab": "moroccan_kebab_1778001592677.png",
    "moroccan_pastilla": "moroccan_pastilla_1778001610209.png",
    "moroccan_dessert": "moroccan_dessert_1778001625285.png",
    "moroccan_drinks": "moroccan_drinks_1778001650157.png"
}

# 1. Copy images
for category_key, filename in images.items():
    src = os.path.join(brain_dir, filename)
    dst = os.path.join(images_dir, f"{category_key}.png")
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"Copied {category_key}.png")
    else:
        print(f"File not found: {src}")

# 2. Update fix_all.py to use these images based on category
fix_all_path = os.path.join(base_dir, "fix_all.py")
with open(fix_all_path, "r", encoding="utf-8") as f:
    fix_all_content = f.read()

mapping_code = """
def get_image_for_category(category):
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
"""

# We need to insert this function and replace the hardcoded src="../images/699eb675fe2588dce3fb4105_prodect-1.avif"
if "get_image_for_category" not in fix_all_content:
    fix_all_content = fix_all_content.replace("# 1. CREATE ALL PRODUCT PAGES", mapping_code + "\n# 1. CREATE ALL PRODUCT PAGES")

# In create_product_page, find the hardcoded image
fix_all_content = re.sub(
    r'src="\.\./images/699eb675fe2588dce3fb4105_prodect-1\.avif"',
    r'src="../images/{get_image_for_category(category)}"',
    fix_all_content
)

# In menu_item_html
if 'def menu_item_html(slug, name, desc, price):' in fix_all_content:
    fix_all_content = fix_all_content.replace(
        'def menu_item_html(slug, name, desc, price):',
        'def menu_item_html(slug, name, desc, price, cat):'
    )
    fix_all_content = re.sub(
        r'src="\.\./images/699eb675fe2588dce3fb4105_prodect-1\.avif"',
        r'src="../images/{get_image_for_category(cat)}"',
        fix_all_content
    )
    # The call to menu_item_html needs to pass cat
    fix_all_content = fix_all_content.replace(
        'items_html = "".join(menu_item_html(*item) for item in items)',
        'items_html = "".join(menu_item_html(*item, cat_name) for item in items)'
    )

with open(fix_all_path, "w", encoding="utf-8") as f:
    f.write(fix_all_content)

print("Updated fix_all.py")

# 3. Update index.html signature dishes images
index_path = os.path.join(base_dir, "index.html")
with open(index_path, "r", encoding="utf-8") as f:
    index_content = f.read()

# Update images in Signature Dishes section
# 699c0fb27c6dafc0e972ba86_top-view-cooked-dough-pasta-with-greens-inside-plate-dark-desk-201.avif -> Couscous Chicken
# 699e92035cf33d715f8baf69_grilled-steaks-with-rosemary-cherry-tomatoes-wooden-board-201.avif -> Wagyu / Lamb Tajine
# 699c0fb27c6dafc0e972ba81_front-view-delicious-cake-concept-1.avif -> Lamb Tajine

index_content = index_content.replace("699c0fb27c6dafc0e972ba86_top-view-cooked-dough-pasta-with-greens-inside-plate-dark-desk-201.avif", "moroccan_couscous.png")
index_content = index_content.replace("699e92035cf33d715f8baf69_grilled-steaks-with-rosemary-cherry-tomatoes-wooden-board-201.avif", "moroccan_kebab.png") # Wagyu
index_content = index_content.replace("699c0fb27c6dafc0e972ba81_front-view-delicious-cake-concept-1.avif", "moroccan_tajine.png")

with open(index_path, "w", encoding="utf-8") as f:
    f.write(index_content)

print("Updated index.html")
