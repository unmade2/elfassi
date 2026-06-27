import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

print("=== Starting Visual Hierarchy Verification ===")

# 1. Check sections presence
sections = [
    "header-section",
    "hero",
    "about",
    "signature",
    "testimonial",
    "services-section",
    "cta-contact",
    "blog",
    "footer"
]

all_sections_present = True
for s in sections:
    present = s in content
    print(f"[{'PASS' if present else 'FAIL'}] Section '{s}' is structurally present.")
    if not present:
        all_sections_present = False

# 2. Check About H2 tag
m = re.search(r'(<h2[^>]*class="[^"]*about-title-02[^"]*"[^>]*>.*?</h2>)', content, re.DOTALL)
if m:
    h2_html = m.group(1)
    h2_len = len(h2_html)
    is_clean = h2_len < 300
    print(f"[{'PASS' if is_clean else 'FAIL'}] About H2 length: {h2_len} chars (Clean: {is_clean}).")
    if is_clean:
        print(f"  Content: {h2_html}")
else:
    print("[FAIL] About H2 not found!")

# 3. Check Testimonial translation shift
testimonial_row_has_shift = "transform: translate3d(-32.108%" in content
print(f"[{'PASS' if not testimonial_row_has_shift else 'FAIL'}] Testimonial row shift reset (Shift absent: {not testimonial_row_has_shift}).")

# 4. Check for blocking opacity:0 styles
opacity_matches = re.findall(r'<[a-zA-Z0-9]+[^>]*style="[^"]*opacity\s*:\s*0[^"]*"[^>]*>', content)
has_blocking_opacity = len(opacity_matches) > 0
print(f"[{'PASS' if not has_blocking_opacity else 'FAIL'}] Blocking opacity:0 styles absent (Found: {len(opacity_matches)}).")
if has_blocking_opacity:
    print("  Matches found:")
    for idx, match in enumerate(opacity_matches[:5]):
        print(f"    - {match}")

# 5. Check Testimonial Step 863 elements
intro_text_present = "From the vibrant, aromatic spices to the beautifully layered pastries, ElFassi transforms traditional Moroccan dining into an unforgettable sensory journey." in content
print(f"[{'PASS' if intro_text_present else 'FAIL'}] Moroccan sensory intro text present.")

tripadvisor_absent = "TripAdvisor" not in content and "tripadvisor" not in content
opentable_absent = "OpenTable" not in content and "opentable" not in content
print(f"[{'PASS' if tripadvisor_absent else 'FAIL'}] TripAdvisor ratings absent.")
print(f"[{'PASS' if opentable_absent else 'FAIL'}] OpenTable ratings absent.")

names = [
    "Emily Watson",
    "Sarah & David Jenkins",
    "Victoria Miller",
    "Hannah &amp; Arthur Pendelton",
    "Thomas Sterling",
    "Jane Harrington"
]
names_all_present = True
for name in names:
    name_present = name in content
    print(f"  - Verified name '{name}': {'PASS' if name_present else 'FAIL'}")
    if not name_present:
        names_all_present = False
print(f"[{'PASS' if names_all_present else 'FAIL'}] All premium testimonial names present.")

print("\n=== Verification Summary ===")
overall_pass = all_sections_present and is_clean and (not testimonial_row_has_shift) and (not has_blocking_opacity) and intro_text_present and tripadvisor_absent and opentable_absent and names_all_present
print(f"OVERALL RESULT: {'PASSED' if overall_pass else 'FAILED'}")
if not overall_pass:
    exit(1)
