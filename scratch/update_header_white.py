import glob, re

templates = sorted(glob.glob("templates/*.html"))

for path in templates:
    if path.endswith("mock.html"):
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    # Replace ONLY the top navbar logo (inside <a class="nav-logo" ...>) with bia_logo.png; preserve bia_logo_dark.png in footer
    new_text = re.sub(
        r'(<a class="nav-logo"[^>]*>\s*<img[^>]*assets/)bia_logo_dark\.png',
        r'\g<1>bia_logo.png',
        text,
        count=1,
    )

    new_text = new_text.replace("20261212_corp_v10", "20261212_white_nav_v11")
    assert new_text != text, f"Expected update in {path}"
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_text)
    print(f"Updated header logo & cache tag in {path}")
