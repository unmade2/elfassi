import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

import sys

# Set stdout to use utf-8
sys.stdout.reconfigure(encoding='utf-8')

# Locate services-section
pattern = r'(<section[^>]*class="[^"]*services-section[^"]*"[^>]*>.*?</section>)'
m = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
if m:
    print("=== services-section ===")
    print(m.group(1)[:2000])
    print("...")
else:
    print("services-section not found.")

# Let's also check for reserve section or reservation elements
pattern_reserve = r'(<section[^>]*class="[^"]*cta-contact[^"]*"[^>]*>.*?</section>)'
m_reserve = re.search(pattern_reserve, content, re.DOTALL | re.IGNORECASE)
if m_reserve:
    print("\n=== cta-contact (Reserve Table) ===")
    print(m_reserve.group(1)[:2000])
    print("...")
else:
    print("cta-contact not found.")
