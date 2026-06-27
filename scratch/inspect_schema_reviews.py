import re
import json

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL)
if m:
    data = json.loads(m.group(1).strip())
    print("Reviews in Schema:")
    for r in data.get("review", []):
        print(f"- Author: {r.get('author', {}).get('name')}")
        print(f"  Body: {r.get('reviewBody')}")
else:
    print("Schema not found.")
