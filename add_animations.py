import os

animation_script = """
<style>
.custom-reveal {
    opacity: 0;
    transform: translateY(40px);
    transition: all 0.8s cubic-bezier(0.25, 1, 0.5, 1);
}
.custom-reveal.active {
    opacity: 1;
    transform: translateY(0);
}
.custom-reveal-scale {
    opacity: 0;
    transform: scale(0.95);
    transition: all 0.8s cubic-bezier(0.25, 1, 0.5, 1);
}
.custom-reveal-scale.active {
    opacity: 1;
    transform: scale(1);
}
</style>
<script>
document.addEventListener("DOMContentLoaded", () => {
    const selectors = ['.page-title-text', '.page-title-text-two', '.section-subtitle', '.section-title', '.menu-collection-item', '.product-single-right-box'];
    
    selectors.forEach(selector => {
        const elements = document.querySelectorAll(selector);
        elements.forEach((el, i) => {
            el.classList.add('custom-reveal');
            // Slight staggered delay for a cascading effect
            el.style.transitionDelay = `${(i % 3) * 0.15}s`;
        });
    });

    const scaleElements = document.querySelectorAll('.product-single-left-main-img-wrap');
    scaleElements.forEach((el) => {
        el.classList.add('custom-reveal-scale');
    });

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                // Unobserve after animating once
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1, rootMargin: "0px 0px -50px 0px" });

    document.querySelectorAll('.custom-reveal, .custom-reveal-scale').forEach(el => {
        observer.observe(el);
    });
});
</script>
"""

def add_animation_to_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        if 'custom-reveal' in content:
            # Already added
            return

        # Inject before </body>
        if '</body>' in content:
            content = content.replace('</body>', animation_script + '\n</body>')
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Added animation to {filepath}")
    except Exception as e:
        print(f"Error processing {filepath}: {e}")

# Apply to menu.html and all dish pages in pages/
pages_dir = 'pages'
if os.path.exists(pages_dir):
    for filename in os.listdir(pages_dir):
        if filename.endswith('.html'):
            filepath = os.path.join(pages_dir, filename)
            add_animation_to_file(filepath)

print("Done adding animations.")
