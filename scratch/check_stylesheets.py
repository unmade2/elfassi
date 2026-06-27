import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Let's extract all <link rel="stylesheet"> or <style> tags
links = re.findall(r'<link[^>]*href="([^"]*)"[^>]*>', content)
print("=== Stylesheet / Links in Head ===")
for l in links:
    print(f"- {l}")

styles = re.findall(r'<style[^>]*>(.*?)</style>', content, re.DOTALL)
print(f"\n=== Custom Style tags: {len(styles)} ===")
for idx, s in enumerate(styles):
    print(f"[{idx+1}] Length: {len(s)} characters")
