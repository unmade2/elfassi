import os

base = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
pages = os.path.join(base, "pages")

order_col = '''<div class="footer-link-wrap-2 order-col" style="opacity: 1; transform: translate3d(0px, 0px, 0px) scale3d(1, 1, 1);"><div class="footer-link-item"><div class="footer-link-item-wrap-3"><div style="color: var(--white); margin-bottom: 10px; font-size: 16px; font-family: 'Gilda Display', sans-serif;">Order Online</div><a href="https://www.doordash.com/en/store/el-fassi-moroccan-cuisine-12355-hagen-ranch-rd-boynton-beach-33779437/63837152/?srsltid=AfmBOopoN19gWZgpfU13ox5l6a-2AnKAqdXAAD4Soa-Carmfi2rBNom2" target="_blank" class="footer-link-3">DoorDash</a><a href="https://www.grubhub.com/restaurant/el-fassi-cousine-12355-hagen-ranch-rd-603-boynton-beach/13723600" target="_blank" class="footer-link-3">Grubhub</a><a href="https://www.ubereats.com/store/el-fassi-moroccan-cuisine/97Z4fHkPSZKrUFLoISUtmg?srsltid=AfmBOooQ0MgrhgZtociFDYLpIh7_UaLjPLEaL-tqcKk6FMWrn33_ghZe" target="_blank" class="footer-link-3">Uber Eats</a></div></div></div>'''

html_files = [os.path.join(base, "index.html")]
for f in os.listdir(pages):
    if f.endswith(".html"):
        html_files.append(os.path.join(pages, f))

count = 0
for fpath in html_files:
    content = open(fpath, "r", encoding="utf-8").read()
    if 'Order Online' not in content:
        target1 = '<a href="../pages/this-chick-is-raw.html" class="footer-link-3">This Chick Is Raw</a></div></div></div>'
        target2 = '<a href="./pages/this-chick-is-raw.html" class="footer-link-3">This Chick Is Raw</a></div></div></div>'
        
        modified = False
        if target1 in content:
            content = content.replace(target1, target1 + order_col)
            modified = True
        elif target2 in content:
            content = content.replace(target2, target2 + order_col)
            modified = True
            
        if modified:
            open(fpath, "w", encoding="utf-8").write(content)
            count += 1

print(f"Updated {count} files.")
