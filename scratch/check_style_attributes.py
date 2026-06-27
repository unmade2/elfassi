import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

sections = ["cta-contact", "blog", "footer"]
for s in sections:
    # Find matching section tag
    m = re.search(rf'<section[^>]*class="[^"]*{s}[^"]*"[^>]*>', content)
    if not m:
        print(f"Section {s} not found!")
        continue
    start_idx = m.start()
    
    # Find next section or closing tag
    next_sec = re.search(r'<section[^>]*class="', content[m.end():])
    if next_sec:
        end_idx = m.end() + next_sec.start()
    else:
        end_idx = content.find('</html>', start_idx)
        if end_idx == -1:
            end_idx = len(content)
            
    sect_html = content[start_idx:end_idx]
    print(f"\n=== Section: {s} ===")
    
    styles = re.findall(r'style="([^"]*)"', sect_html)
    for i, sty in enumerate(styles):
        print(f"  [{i+1}] '{sty}'")
