"""Create a logo + name image for your profile README.

Usage:  python add_tech.py <icon-id> <Name>
Example: python add_tech.py kubernetes Kubernetes
Icon ids are listed at https://github.com/tandpfun/skill-icons
"""
import base64, html, pathlib, sys, urllib.request

def build(icon_id, name, icon=None):
    if icon is None:
        req = urllib.request.Request(f"https://skillicons.dev/icons?i={icon_id}",
                                     headers={"User-Agent": "Mozilla/5.0"})
        icon = urllib.request.urlopen(req).read()
    if len(icon) < 500:
        sys.exit(f"No icon found for '{icon_id}'. Check the id.")
    data = base64.b64encode(icon).decode()
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="76" height="60" viewBox="0 0 76 60">'
        f'<image x="19" y="0" width="38" height="38" href="data:image/svg+xml;base64,{data}"/>'
        '<text x="38" y="54" text-anchor="middle" fill="#848d97" '
        f'font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="12">{html.escape(name)}</text>'
        '</svg>'
    )
    out = pathlib.Path("assets/tech") / f"{icon_id}.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    print(f'<img src="./assets/tech/{icon_id}.svg" alt="{html.escape(name)}"/>')

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build(sys.argv[1], sys.argv[2])
