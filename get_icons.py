import urllib.request
def get_icon(name, out_name):
    url = f'https://unpkg.com/lucide-static@latest/icons/{name}.svg'
    req = urllib.request.urlopen(url)
    svg = req.read().decode('utf-8')
    svg = svg.replace('currentColor', '#1B3C2D').replace('stroke-width="2"', 'stroke-width="1.66667"').replace('width="24"', 'width="32"').replace('height="24"', 'height="32"')
    with open(f'images/{out_name}.svg', 'w') as f:
        f.write(svg)
    print(f"Saved {out_name}.svg")

get_icon('salad', 'caesar-icon')
get_icon('vegan', 'moroccan-icon')
