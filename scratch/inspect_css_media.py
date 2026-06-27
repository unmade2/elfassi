with open("styles/elfassi.webflow.shared.079726abe.css", "r", encoding="utf-8") as f:
    css = f.read()

# Custom parser for CSS media queries with nested curly braces
import re

print("=== Parsing CSS Media Queries ===")

pos = 0
while True:
    match = re.search(r'@media\b', css[pos:])
    if not match:
        break
    start_idx = pos + match.start()
    
    # Find the opening brace of media query
    open_brace_idx = css.find('{', start_idx)
    if open_brace_idx == -1:
        break
    
    # Scan to find the matching closing brace, tracking nested braces
    brace_count = 1
    i = open_brace_idx + 1
    while brace_count > 0 and i < len(css):
        if css[i] == '{':
            brace_count += 1
        elif css[i] == '}':
            brace_count -= 1
        i += 1
    
    block_content = css[open_brace_idx:i]
    media_query_header = css[start_idx:open_brace_idx].strip()
    
    # If this block mentions slider or blog-item, print it
    if "slider" in block_content or "blog-item" in block_content:
        print(f"\n{media_query_header} {{")
        # Find matching lines inside the media query block
        for line in block_content.split('\n'):
            if any(x in line for x in [".slider", ".blog-item", "display"]):
                print(f"  {line.strip()}")
        print("}")
        
    pos = i
