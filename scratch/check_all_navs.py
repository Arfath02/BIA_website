import glob, re

templates = sorted(glob.glob("templates/*.html"))
for path in templates:
    if path.endswith("mock.html"):
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    m = re.search(r'<div class="nav-links">[\s\S]*?<button class="nav-toggle"', text)
    print(f"{path}: nav_block_found={bool(m)}, chevrons={text.count('&#9662;')}")
