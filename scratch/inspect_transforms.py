import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Find all occurrences of style="..." containing transform or translate3d
matches = re.finditer(r'<([a-zA-Z0-9]+)[^>]*style="([^"]*(?:transform|translate3d|translateX|translateY)[^"]*)"[^>]*>', content)
print("=== Elements with Hardcoded Transforms ===")
for i, m in enumerate(matches):
    tag = m.group(1)
    style = m.group(2)
    start = max(0, m.start() - 80)
    end = min(len(content), m.end() + 120)
    context = content[start:end].replace('\n', ' ')
    print(f"\nTransform {i+1}: Tag <{tag}>, Style: '{style}'")
    print(f"  Context: ... {context[:180]} ...")
