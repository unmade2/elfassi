import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<section[^>]*class="[^"]*blog[^"]*"[^>]*>(.*?)</section>', content, re.DOTALL)
if m:
    html = m.group(1)
    # Print the skeleton of tags by replacing text content with indentations
    lines = html.split('\n')
    indent = 0
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        
        # Look for tags
        tags = re.findall(r'<(/?[a-zA-Z0-9_-]+)[^>]*>', stripped)
        for t in tags:
            if t.startswith('/'):
                indent = max(0, indent - 2)
                # print(" " * indent + f"</{t[1:]}>")
            else:
                # Print tag details
                # find the original tag string for details
                full_tag = re.search(rf'<{t}[^>]*>', stripped)
                tag_str = full_tag.group(0) if full_tag else f"<{t}>"
                # Keep it concise
                if len(tag_str) > 120:
                    tag_str = tag_str[:117] + "..."
                # Only print interesting tags
                if any(x in tag_str for x in ["section", "container", "blog", "dyn", "role"]):
                    print(" " * indent + tag_str)
                
                # If tag is not self-closing, increase indent (simplified)
                if not (t.startswith('img') or t.startswith('br') or t.startswith('input') or tag_str.endswith('/>')):
                    indent += 2
else:
    print("Blog section not found!")
