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

for path in files:
    if 'mock.html' in path: continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    c_nav = create_nav_target in content
    i_nav = impact_nav_target in content
    c_foot = create_footer_target in content
    i_foot = impact_footer_target in content
    print(f"{path}: c_nav={c_nav}, i_nav={i_nav}, c_foot={c_foot}, i_foot={i_foot}")
