import glob, re

templates = sorted(glob.glob("templates/*.html"))

connect_dropdown_re = re.compile(
    r'[ \t]*<div class="nav-item">\s*<span class="nav-parent">\s*CONNECT[\s\S]*?</div>\s*</div>\s*'
)

for path in templates:
    if path.endswith("mock.html"):
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    is_home = path.replace("\\", "/").endswith("templates/index.html")
    is_contact = path.replace("\\", "/").endswith("templates/contact.html")
    contact_cls = "nav-direct-link active" if is_contact else "nav-direct-link"

    replacement = f'\n      <a href="/contact" class="{contact_cls}">CONNECT</a>\n    '
    new_text, count = connect_dropdown_re.subn(replacement, text, count=1)
    assert count == 1, f"Failed on {path}: count={count}"

    # Also bump cache buster to v3
    new_text = new_text.replace("20261209_shahi_nav_v2", "20261209_shahi_nav_v3")

    with open(path, "w", encoding="utf-8") as f:
        f.write(new_text)
    print(f"Updated {path} (is_contact={is_contact})")
