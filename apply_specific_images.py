import os
import shutil
import glob
import re

base_dir = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
brain_dir = r"C:\Users\unmad\.gemini\antigravity\brain\3c388648-4a7a-4247-b27e-5466cfdf76cc"
images_dir = os.path.join(base_dir, "images")

# The specific files I generated successfully:
images = {
    "breakfast-fassi": "breakfast_fassi_1778001951965.png",
    "breakfast-chamali": "breakfast_chamali_1778001967796.png",
    "couscous-chicken": "couscous_chicken_1778001983027.png",
    "couscous-lamb": "couscous_lamb_1778001996520.png",
    "vegetarian-couscous": "vegetarian_couscous_1778002014888.png",
    "caesar-salad": "caesar_salad_1778002031418.png",
    "moroccan-salad": "moroccan_salad_1778002051327.png"
}

# 1. Copy images
for slug, filename in images.items():
    src = os.path.join(brain_dir, filename)
    dst = os.path.join(images_dir, f"{slug}.png")
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f"Copied {slug}.png")
    else:
        print(f"File not found: {src}")

# 2. Update fix_all.py to map per-dish or fallback to category
fix_all_path = os.path.join(base_dir, "fix_all.py")
with open(fix_all_path, "r", encoding="utf-8") as f:
    fix_all_content = f.read()

mapping_code = """
import os
def get_image_for_dish(slug, category):
    # Check if a specific image exists for the dish
    if os.path.exists(os.path.join(r"c:\\Users\\unmad\\OneDrive\\Desktop\\Cursor\\elfaassi website\\images", f"{slug}.png")):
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
"""

# Replace the old get_image_for_category function with get_image_for_dish
if "def get_image_for_category" in fix_all_content:
    # We will just replace the whole function block. It ends right before "# 1. CREATE ALL PRODUCT PAGES"
    start_idx = fix_all_content.find("def get_image_for_category")
    end_idx = fix_all_content.find("# 1. CREATE ALL PRODUCT PAGES")
    fix_all_content = fix_all_content[:start_idx] + mapping_code + "\n" + fix_all_content[end_idx:]
    
    # Replace usages in create_product_page
    fix_all_content = fix_all_content.replace(
        'src="../images/{get_image_for_category(category)}"',
        'src="../images/{get_image_for_dish(slug, category)}"'
    )
    
    # Replace usages in menu_item_html
    fix_all_content = fix_all_content.replace(
        'src="../images/{get_image_for_category(cat)}"',
        'src="../images/{get_image_for_dish(slug, cat)}"'
    )

with open(fix_all_path, "w", encoding="utf-8") as f:
    f.write(fix_all_content)

print("Updated fix_all.py")

# 3. Update index.html signature dishes images specifically since we have new specific ones
index_path = os.path.join(base_dir, "index.html")
with open(index_path, "r", encoding="utf-8") as f:
    index_content = f.read()

index_content = index_content.replace("moroccan_couscous.png", "couscous-chicken.png")
# We also generated a specific image for caesar-salad and moroccan-salad, but they were already updated to icons previously. 
# Wait, the signature dishes images inside index.html for Couscous Chicken, Wagyu, Lamb Tajine:
# I used "moroccan_couscous.png" for Couscous Chicken previously. I can change it to "couscous-chicken.png".
# I used "moroccan_kebab.png" for Wagyu (couscous-lamb). I will change it to "couscous-lamb.png".
index_content = index_content.replace("moroccan_kebab.png", "couscous-lamb.png") 

with open(index_path, "w", encoding="utf-8") as f:
    f.write(index_content)

print("Updated index.html")
