import glob, re

for path in ['templates/index.html', 'templates/story.html', 'templates/fabrics.html']:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    m = re.search(r'<div class="nav-item">[\s\S]*?DISCOVER[\s\S]*?</div>\s*</div>', content)
    if m:
        print(f"--- {path} ---")
        print(m.group(0))
