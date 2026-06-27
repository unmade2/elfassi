import re

with open("styles/elfassi.webflow.shared.079726abe.css", "r", encoding="utf-8") as f:
    css = f.read()

# Let's find all CSS variable declarations
vars = re.findall(r'(--[a-zA-Z0-9_\-]+)\s*:', css)
print(f"Total CSS variables found: {len(vars)}")
for v in sorted(list(set(vars)))[:50]: # print first 50 unique variables
    print(v)
