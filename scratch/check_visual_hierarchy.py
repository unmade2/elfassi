import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Let's find all sections
sections = re.findall(r'(<section[^>]*>.*?</section>)', content, re.DOTALL)
print(f"Total sections found: {len(sections)}")

for i, sect in enumerate(sections):
    # Get section tag and classes
    tag_match = re.match(r'<section[^>]*class="([^"]*)"[^>]*>', sect)
    sect_classes = tag_match.group(1) if tag_match else "unknown"
    print(f"\n[{i+1}] Section Class: {sect_classes}")
    
    # Find all h1, h2, h3 tags
    headings = re.findall(r'<(h[1-6])[^>]*>(.*?)</\1>', sect, re.DOTALL)
    if headings:
        print("  Headings:")
        for htag, htext in headings:
            clean_text = re.sub(r'<[^>]*>', '', htext).strip().replace('\n', ' ')
            print(f"    - <{htag}>: {clean_text}")
    else:
        print("  Headings: None")
        
    # Find section-subtitle elements
    subtitles = re.findall(r'<p[^>]*class="[^"]*(?:subtitle|intro)[^"]*"[^>]*>(.*?)</p>', sect, re.DOTALL)
    if subtitles:
        print("  Subtitles/Intros:")
        for sub in subtitles:
            clean_text = re.sub(r'<[^>]*>', '', sub).strip().replace('\n', ' ')
            print(f"    - Subtitle: {clean_text[:100]}")
