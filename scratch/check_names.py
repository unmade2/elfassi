import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Let's find all occurrences of names
print("=== All matches of Sarah in file ===")
for m in re.finditer(r'Sarah', content):
    start = max(0, m.start() - 30)
    end = min(len(content), m.end() + 30)
    print(f"Index {m.start()}: {repr(content[start:end])}")

print("\n=== All matches of Jenkins in file ===")
for m in re.finditer(r'Jenkins', content):
    start = max(0, m.start() - 30)
    end = min(len(content), m.end() + 30)
    print(f"Index {m.start()}: {repr(content[start:end])}")

print("\n=== All matches of Pendelton in file ===")
for m in re.finditer(r'Pendelton', content):
    start = max(0, m.start() - 30)
    end = min(len(content), m.end() + 30)
    print(f"Index {m.start()}: {repr(content[start:end])}")
