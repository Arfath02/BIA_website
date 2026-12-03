import glob

files = glob.glob('templates/*.html')
nav_target = '''        <div class="nav-dropdown">
          <a href="/story">Our Story</a>
          <a href="/story#leadership">Leadership</a>
          <a href="/quality">Quality</a>
          <a href="/certifications">Certifications</a>
        </div>'''

footer_target = '''        <div class="footer-col">
          <span>DISCOVER</span>
          <a href="/story">Our Story</a>
          <a href="/story#leadership">Leadership</a>
          <a href="/quality">Quality</a>
          <a href="/certifications">Certifications</a>
        </div>'''

for path in files:
    if 'mock.html' in path:
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    has_nav = nav_target in content
    has_footer = footer_target in content
    print(f"{path}: nav_target={has_nav}, footer_target={has_footer}")
