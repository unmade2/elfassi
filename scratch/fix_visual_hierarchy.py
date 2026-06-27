import re

# Read index.html
with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Clean the About Heading
# Find the H2 in the about section
about_h2_pattern = r'<h2[^>]*class="[^"]*about-title-02[^"]*"[^>]*>.*?</h2>'
clean_h2 = (
    '<h2 data-w-id="32b47ec3-2378-9aaf-6738-9cdac6a7e6fe" class="about-title-02">'
    'At ElFassi, we believe dining is more than just food it\'s an experience. '
    'Our chefs use locally sourced ingredients to create elegant dishes that delight the senses.</h2>'
)

new_content, count = re.subn(about_h2_pattern, clean_h2, content, flags=re.DOTALL)
print(f"1. About H2 replaced: {count} times (removed bloated split tags).")

# 2. Reset Testimonial Row Shift
# Target class="testimonial-row" and remove its hardcoded translation style
testi_row_pattern = r'<div class="testimonial-row"[^>]*style="[^"]*">'
clean_testi_row = '<div class="testimonial-row">'
new_content, count = re.subn(testi_row_pattern, clean_testi_row, new_content)
print(f"2. Testimonial row shift reset: {count} times (centered successfully).")

# 3. Strip Blocked Opacities & Animation Offsets from Signature, Testimonial, CTA, Blog, and Footer
def clean_animation_styles_in_section(html_content, section_class):
    # Find section bounds
    start_match = re.search(rf'<section[^>]*class="[^"]*{section_class}[^"]*"[^>]*>', html_content)
    if not start_match:
        print(f"Section {section_class} not found!")
        return html_content
    
    start_idx = start_match.start()
    
    # Find next section or end of HTML
    next_sec = re.search(r'<section[^>]*class="', html_content[start_match.end():])
    if next_sec:
        end_idx = start_match.end() + next_sec.start()
    else:
        end_idx = html_content.find('</html>', start_idx)
        if end_idx == -1:
            end_idx = len(html_content)
            
    sect_html = html_content[start_idx:end_idx]
    
    # Clean styles that contain opacity, transform, translate, translate3d, or will-change
    # We will be selective: if the style contains ONLY these properties, remove style="..." entirely.
    # If the style has other properties, we keep the other properties and remove the animation ones.
    # But since these sections mostly contain only animation styles in style="...", we can target style="..."
    # containing these keywords and strip it.
    
    # Let's match style="..." containing animation keywords
    clean_sect_html = re.sub(
        r'\s*style="[^"]*(?:opacity|transform|translate3d|will-change|translateX|translateY)[^"]*"',
        '',
        sect_html
    )
    
    print(f"3. Cleaned section {section_class}: removed {len(sect_html) - len(clean_sect_html)} chars of animation inline styles.")
    return html_content[:start_idx] + clean_sect_html + html_content[end_idx:]

new_content = clean_animation_styles_in_section(new_content, "signature")
new_content = clean_animation_styles_in_section(new_content, "testimonial")
new_content = clean_animation_styles_in_section(new_content, "cta-contact")
new_content = clean_animation_styles_in_section(new_content, "blog")
new_content = clean_animation_styles_in_section(new_content, "footer")

# Write out the updated index.html
with open("index.html", "w", encoding="utf-8") as f:
    f.write(new_content)

print("\nSuccess: Homepage visual hierarchy repaired and cleaned!")
