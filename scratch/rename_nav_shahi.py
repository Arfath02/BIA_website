import glob, re

templates = sorted(glob.glob("templates/*.html"))

replacements = [
    ("DISCOVER", "WHO WE ARE"),
    ("CREATE", "WHAT WE DO"),
    ("IMPACT", "SUSTAINABILITY"),
]

for path in templates:
    if path.endswith("mock.html"):
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    # Only replace exact nav/footer category labels inside <span class="nav-parent"> and <div class="footer-col"><span>...</span>
    new_text = text
    for old_lbl, new_lbl in replacements:
        new_text = re.sub(
            rf'(<span class="nav-parent">\s*){re.escape(old_lbl)}(\s*<span class="nav-arrow">)',
            rf'\g<1>{new_lbl}\g<2>',
            new_text,
        )
        new_text = re.sub(
            rf'(<div class="footer-col">\s*<span>){re.escape(old_lbl)}(</span>)',
            rf'\g<1>{new_lbl}\g<2>',
            new_text,
        )

    # Bump cache version
    new_text = new_text.replace("20261209_film_tv_v5", "20261209_shahi_redesign_v6")
    new_text = new_text.replace("20261209_shahi_nav_v3", "20261209_shahi_redesign_v6")

    assert new_text != text, f"Expected updates in {path}"
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_text)
    print(f"Updated nav & footer labels in {path}")
