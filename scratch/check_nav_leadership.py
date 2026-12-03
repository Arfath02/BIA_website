import glob, re

files = glob.glob('templates/*.html')
print(f"Total HTML templates: {len(files)}")

for path in files:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check nav dropdown occurrences
    nav_drops = re.findall(r'<div class="nav-dropdown">[\s\S]*?</div>', content)
    found_in_nav = any('leadership' in d.lower() for d in nav_drops)
    
    # Check footer occurrences
    footer_cols = re.findall(r'<div class="footer-col">[\s\S]*?</div>', content)
    found_in_footer = any('leadership' in c.lower() for c in footer_cols)
    
    print(f"{path}: nav={found_in_nav}, footer={found_in_footer}")
