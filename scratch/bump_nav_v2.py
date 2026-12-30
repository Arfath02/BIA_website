import glob, re

templates = sorted(glob.glob("templates/*.html"))
new_ver = "20261209_shahi_nav_v2"

for path in templates:
    if path.endswith("mock.html"):
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    updated = re.sub(
        r"(filename='(?:css/main\.css|css/dropdown_nav\.css|js/main\.js)'\)\s*\}\}\?v=)[^\s\"']+",
        rf"\g<1>{new_ver}",
        text,
    )

    assert updated != text, f"No cache version updated in {path}"
    with open(path, "w", encoding="utf-8") as f:
        f.write(updated)
    print(f"Bumped {path} -> {new_ver}")
