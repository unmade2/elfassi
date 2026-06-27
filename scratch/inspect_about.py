import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'(<h2[^>]*class="[^"]*about-title-02[^"]*"[^>]*>.*?</h2>)', content, re.DOTALL)
if m:
    h2_html = m.group(1)
    print(f"Total characters: {len(h2_html)}")
    print(h2_html[:1000])
    print("...")
    print(h2_html[-1000:])
else:
    print("H2 about title not found!")
