import glob, re

templates = sorted(glob.glob("templates/*.html"))

chevron_svg = (
    '<span class="nav-arrow">'
    '<svg width="10" height="6" viewBox="0 0 10 6" fill="none" '
    'stroke="currentColor" stroke-width="1.4" stroke-linecap="round" '
    'stroke-linejoin="round" aria-hidden="true">'
    '<path d="M1 1l4 4 4-4"/></svg></span>'
)

def make_nav_block(is_home: bool) -> str:
    home_cls = "nav-home-link active" if is_home else "nav-home-link"
    return f'''    <div class="nav-links">
      <a href="/" class="{home_cls}">HOME</a>

      <div class="nav-item">
        <span class="nav-parent">
          DISCOVER {chevron_svg}
        </span>
        <div class="nav-dropdown">
          <a href="/story">Our Story</a>
          <a href="/quality">Quality</a>
          <a href="/certifications">Certifications</a>
        </div>
      </div>

      <div class="nav-item">
        <span class="nav-parent">
          CREATE {chevron_svg}
        </span>
        <div class="nav-dropdown">
          <a href="/fabrics">Fabric &amp; Technologies</a>
          <a href="/innovation">Innovation</a>
          <a href="/ecosystem">BIA &times; Classic</a>
        </div>
      </div>

      <div class="nav-item">
        <span class="nav-parent">
          IMPACT {chevron_svg}
        </span>
        <div class="nav-dropdown">
          <a href="/responsibility">Responsibility</a>
          <a href="/people">People</a>
          <a href="/people#careers">Careers</a>
        </div>
      </div>

      <div class="nav-item">
        <span class="nav-parent">
          CONNECT {chevron_svg}
        </span>
        <div class="nav-dropdown">
          <a href="/contact">Contact</a>
          <a href="https://www.linkedin.com/company/bia-textiles/home/" target="_blank"
            rel="noopener noreferrer">LinkedIn</a>
          <a href="https://youtu.be/yFXW2AU-KOw?si=wiaUkH6z6B8GM7qV" target="_blank"
            rel="noopener noreferrer">YouTube</a>
        </div>
      </div>
    </div>

'''

pattern = re.compile(r'[ \t]*<div class="nav-links">[\s\S]*?(?=[ \t]*<button class="nav-toggle")')

for path in templates:
    if path.endswith("mock.html"):
        continue
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    is_home = path.replace("\\", "/").endswith("templates/index.html")
    new_text, count = pattern.subn(make_nav_block(is_home), text, count=1)
    assert count == 1, f"Failed on {path}: count={count}"
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_text)
    print(f"Updated nav HTML in {path} (is_home={is_home})")
