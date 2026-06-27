import os

css_to_remove = """
/* Creative Hover Animations for Menu and Signature Items */

.menu-collection-link {
    display: block;
    text-decoration: none;
    color: inherit;
}

.menu-collection-item {
    transition: transform 0.6s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.6s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.4s ease;
    border-radius: 12px;
    position: relative;
    overflow: hidden;
    padding: 10px; /* Slight padding to give the shadow room inside if needed, or we can just scale */
}

/* Bouncy scale up and slight lift */
.menu-collection-item:hover {
    transform: translateY(-6px) scale(1.02);
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3), 0 5px 15px rgba(0, 0, 0, 0.2);
    z-index: 10;
}

/* Subtle image zoom and rotate */
.menu-collection-img-wrap {
    overflow: hidden;
    border-radius: 8px;
}

.menu-collection-img, .signature-collection-item-img, .signature-collection-img {
    transition: transform 0.8s cubic-bezier(0.25, 1, 0.5, 1);
    transform-origin: center;
}

.menu-collection-item:hover .menu-collection-img {
    transform: scale(1.08) rotate(1.5deg);
}

/* Title color change on hover */
.menu-collection-item-right-title {
    transition: color 0.4s cubic-bezier(0.25, 1, 0.5, 1), transform 0.4s cubic-bezier(0.25, 1, 0.5, 1);
}

.menu-collection-item:hover .menu-collection-item-right-title {
    color: #e2a856; /* Warm golden/orange accent */
    transform: translateX(3px); /* slight slide right */
}

.menu-collection-item-pricing {
    transition: transform 0.4s cubic-bezier(0.25, 1, 0.5, 1);
}

.menu-collection-item:hover .menu-collection-item-pricing {
    transform: translateX(-3px); /* slight slide left */
}

/* Apply similar creative effects to signature items on homepage */
.signature-collection-item-wrap {
    transition: transform 0.6s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.6s cubic-bezier(0.34, 1.56, 0.64, 1);
    border-radius: 12px;
}

.signature-collection-item-wrap:hover {
    transform: translateY(-6px) scale(1.02);
    box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
}

.signature-collection-item-wrap:hover .signature-collection-item-img,
.signature-collection-item-wrap:hover .signature-collection-img {
    transform: scale(1.08) rotate(1.5deg);
}

.signature-collection-item-wrap:hover .signature-text {
    color: #e2a856;
    transform: translateX(3px);
    transition: all 0.4s ease;
}
"""

css_file = os.path.join('styles', 'elfassi.webflow.shared.079726abe.css')

try:
    with open(css_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    if 'Creative Hover Animations' in content:
        content = content.replace('\n' + css_to_remove, '')
        content = content.replace(css_to_remove, '') # fallback
        with open(css_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Successfully removed hover animations.")
    else:
        print("Hover animations not found.")
except Exception as e:
    print(f"Error: {e}")
