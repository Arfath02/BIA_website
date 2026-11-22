import glob

files = glob.glob('templates/*.html')

nav_target = '''        <div class="nav-dropdown">
          <a href="/story">Our Story</a>
          <a href="/story#leadership">Leadership</a>
          <a href="/quality">Quality</a>
          <a href="/certifications">Certifications</a>
        </div>'''

nav_replacement = '''        <div class="nav-dropdown">
          <a href="/story">Our Story</a>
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

footer_replacement = '''        <div class="footer-col">
          <span>DISCOVER</span>
          <a href="/story">Our Story</a>
          <a href="/quality">Quality</a>
          <a href="/certifications">Certifications</a>
        </div>'''

updated_count = 0
for path in files:
    if 'mock.html' in path:
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content.replace(nav_target, nav_replacement)
    new_content = new_content.replace(footer_target, footer_replacement)
    
    if new_content != content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated_count += 1
        print(f"Updated {path}")

print(f"Successfully updated {updated_count} templates.")
