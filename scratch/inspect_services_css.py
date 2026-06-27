import re

with open("styles/elfassi.webflow.shared.079726abe.css", "r", encoding="utf-8") as f:
    css = f.read()

# Let's search for services in the stylesheet
matches = re.finditer(r'\.[a-zA-Z0-9\-]*services[a-zA-Z0-9\-]*\b[^{]*\{([^}]*)\}', css)
print("=== Services CSS rules in main stylesheet ===")
count = 0
for m in matches:
    count += 1
    print(f"[{count}] {m.group(0)}")
