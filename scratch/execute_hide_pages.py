import glob

files = glob.glob('templates/*.html')

create_nav_target = '''        <div class="nav-dropdown">
          <a href="/fabrics">Fabric &amp; Technologies</a>
          <a href="/innovation">Innovation</a>
          <a href="/inside">Inside BIA</a>
          <a href="/ecosystem">BIA &times; Classic</a>
        </div>'''

create_nav_replacement = '''        <div class="nav-dropdown">
          <a href="/fabrics">Fabric &amp; Technologies</a>
          <a href="/innovation">Innovation</a>
          <a href="/ecosystem">BIA &times; Classic</a>
        </div>'''

impact_nav_target = '''        <div class="nav-dropdown">
          <a href="/responsibility">Responsibility</a>
          <a href="/people">People</a>
          <a href="/stories">Insights</a>
          <a href="/people#careers">Careers</a>
        </div>'''

impact_nav_replacement = '''        <div class="nav-dropdown">
          <a href="/responsibility">Responsibility</a>
          <a href="/people">People</a>
          <a href="/people#careers">Careers</a>
        </div>'''

create_footer_target = '''        <div class="footer-col">
          <span>CREATE</span>
          <a href="/fabrics">Fabric &amp; Technologies</a>
          <a href="/innovation">Innovation</a>
          <a href="/inside">Inside BIA</a>
          <a href="/ecosystem">BIA &times; Classic</a>
        </div>'''

create_footer_replacement = '''        <div class="footer-col">
          <span>CREATE</span>
          <a href="/fabrics">Fabric &amp; Technologies</a>
          <a href="/innovation">Innovation</a>
          <a href="/ecosystem">BIA &times; Classic</a>
        </div>'''

impact_footer_target = '''        <div class="footer-col">
          <span>IMPACT</span>
          <a href="/responsibility">Responsibility</a>
          <a href="/people">People</a>
          <a href="/stories">Insights</a>
          <a href="/people#careers">Careers</a>
        </div>'''

impact_footer_replacement = '''        <div class="footer-col">
          <span>IMPACT</span>
          <a href="/responsibility">Responsibility</a>
          <a href="/people">People</a>
          <a href="/people#careers">Careers</a>
        </div>'''

updated = 0
for path in files:
    if 'mock.html' in path: continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content.replace(create_nav_target, create_nav_replacement)
    new_content = new_content.replace(impact_nav_target, impact_nav_replacement)
    new_content = new_content.replace(create_footer_target, create_footer_replacement)
    new_content = new_content.replace(impact_footer_target, impact_footer_replacement)
    
    if new_content != content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated += 1
        print(f"Updated {path}")

print(f"Successfully hidden pages in {updated} templates.")
