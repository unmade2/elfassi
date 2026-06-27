"""Fix reservation page and spelling across all pages."""
import os

BASE = r"c:\Users\unmad\OneDrive\Desktop\Cursor\elfaassi website"
PAGES = os.path.join(BASE, "pages")

def read(p): return open(p,"r",encoding="utf-8").read()
def write(p,c): open(p,"w",encoding="utf-8").write(c)

all_html = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith('.html')]
all_html += [os.path.join(PAGES, f) for f in os.listdir(PAGES) if f.endswith('.html')]

print("=== Fixing spelling and content across all pages ===")
for fpath in all_html:
    c = read(fpath)
    orig = c
    
    # Fix "Researve" -> "Reserve" everywhere
    c = c.replace('Researve a Table', 'Reserve a Table')
    c = c.replace('Researve', 'Reserve')
    
    # Fix "Resarvation" -> "Reservation"
    c = c.replace('Resarvation', 'Reservation')
    c = c.replace('resarvation', 'reservation')
    
    # Fix "Elara" -> "ElFassi" (remaining references)
    c = c.replace('at Elara', 'at ElFassi')
    c = c.replace('your table at ElFassi.', 'your table at ElFassi.')  # idempotent
    c = c.replace('"name": "Elara"', '"name": "ElFassi"')
    c = c.replace('ElFassi turns 10', 'ElFassi Turns 10')
    
    # Fix old dish names on the reservation page
    c = c.replace('>Wild mushroom ravioli<', '>Couscous Chicken<')
    c = c.replace('Handmade pasta filled with forest mushrooms and ricotta, drizzled with sage butter.', 'Traditional Moroccan couscous served with tender chicken and seasonal vegetables.')
    c = c.replace('>Black truffle risotto<', '>Caesar Salad<')
    c = c.replace('Ideal for romantic dinners or private celebrations.', 'Fresh romaine lettuce with chicken, parmesan, and croutons.')
    c = c.replace('>Pan-seared sea bass<', '>Moroccan Salad<')
    c = c.replace('Soft lighting, live music, and refined atmosphere.', 'Traditional salad with tomatoes, onions, cucumber, and olive oil.')
    c = c.replace('>Dark chocolate soufflé<', '>Lamb Tajine<')
    c = c.replace('A delicate balance of rich cocoa and molten heart.', 'Slow cooked lamb with Moroccan spices, served in a traditional tajine.')
    
    # Fix description meta on reservation page
    c = c.replace('Book your table at Elara for an intimate dinner', 'Book your table at ElFassi for an intimate dinner')
    c = c.replace('Experience modern dining with handcrafted dishes in a refined atmosphere.', 'Experience authentic Moroccan dining in a warm and welcoming atmosphere.')
    c = c.replace('Modern dining restaurant offering handcrafted dishes in a refined atmosphere with soft lighting and live music.', 'Authentic Moroccan restaurant in Boynton Beach, FL offering traditional dishes in a warm atmosphere.')
    c = c.replace('"servesCuisine": "Modern cuisine"', '"servesCuisine": "Moroccan"')
    
    # Fix heading on reservation page
    c = c.replace('Reserve Your Table at ElFassi', 'Reserve Your Table')
    c = c.replace("Whether it's an intimate dinner or a special celebration, your perfect table awaits at ElFassi.", "Whether it's an intimate dinner or a special celebration, your perfect table awaits at ElFassi Restaurant, Boynton Beach.")
    c = c.replace('A Culinary Journey Beyond Ordinary', 'A Culinary Journey Through Morocco')
    
    if c != orig:
        write(fpath, c)
        print(f"  Fixed: {os.path.basename(fpath)}")

print("\n=== ALL FIXES APPLIED ===")
