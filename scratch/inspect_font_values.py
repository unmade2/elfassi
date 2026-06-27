import re

with open("styles/elfassi.webflow.shared.079726abe.css", "r", encoding="utf-8") as f:
    css = f.read()

# Search for the declarations of the variables in the root selector
m = re.search(r':root\s*\{([^}]*)\}', css)
if m:
    root_content = m.group(1)
    variables = [
        "--_size---h1--font-family",
        "--_size---h2--font-family",
        "--_size---h3--font-family",
        "--_size---body--font-family",
        "--_colors---color-secondary",
        "--_colors---color-primary-light"
    ]
    for var in variables:
        vm = re.search(rf'{var}\s*:\s*([^;]+);', root_content)
        print(f"{var} = {vm.group(1).strip() if vm else 'Not found'}")
else:
    print(":root selector not found in stylesheet.")
