import glob, re

templates = sorted(glob.glob("templates/*.html"))
new_ver = "20261209_dark_theme_v1"

for path in templates:
    if path.endswith("mock.html"):
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    # Bump version query parameter specifically on main.css, dropdown_nav.css, and main.js
    updated = re.sub(
        r"(filename='(?:css/main\.css|css/dropdown_nav\.css|js/main\.js)'\)\s*\}\}\?v=)[^\s\"']+",
        rf"\g<1>{new_ver}",
        text,
    )

    if updated != text:
        with open(path, "w", encoding="utf-8") as f:
            f.write(updated)
        print(f"Bumped cache version in {path}")
    else:
        print(f"WARNING: no match in {path}")
