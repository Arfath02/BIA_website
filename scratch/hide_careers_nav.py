import glob, re

templates = sorted(glob.glob("templates/*.html"))

for path in templates:
    if path.endswith("mock.html"):
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    # Remove Careers link line from nav dropdown and footer column
    updated = re.sub(r'[ \t]*<a href="/people#careers">Careers</a>\r?\n', '', text)
    updated = updated.replace("20261210_people_creative_v7", "20261210_hide_careers_v8")
    updated = updated.replace("20261209_shahi_redesign_v6", "20261210_hide_careers_v8")

    assert updated != text, f"Expected updates in {path}"
    with open(path, "w", encoding="utf-8") as f:
        f.write(updated)
    print(f"Removed Careers link in {path}")
