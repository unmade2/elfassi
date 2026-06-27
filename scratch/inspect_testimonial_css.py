import re

with open("styles/elfassi.webflow.shared.079726abe.css", "r", encoding="utf-8") as f:
    css = f.read()

# Search for classes: testimonial-row, testimonial-wrap, testimonial-item, w-slider
classes = ["testimonial-row", "testimonial-wrap", "testimonial-item", "clint-review-wrap"]
for cls in classes:
    print(f"\n=== CSS rules for .{cls} ===")
    # Find selector matching this class
    matches = re.finditer(r'\.' + re.escape(cls) + r'\b[^{]*\{([^}]*)\}', css)
    for m in matches:
        print(f"Selector block: {m.group(0)}")
