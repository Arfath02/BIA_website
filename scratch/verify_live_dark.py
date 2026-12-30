import urllib.request

routes = [
    "/", "/story", "/quality", "/certifications",
    "/fabrics", "/innovation", "/ecosystem",
    "/responsibility", "/people", "/contact",
]

for port in (5000, 5010):
    print(f"=== Checking port {port} ===")
    for r in routes:
        url = f"http://127.0.0.1:{port}{r}"
        with urllib.request.urlopen(url, timeout=5) as resp:
            html = resp.read().decode("utf-8", errors="replace")
            has_dark_logo = "bia_logo_dark.png" in html
            has_ver = "20261209_dark_theme_v1" in html
            has_light = "20261204_white_theme" in html
            print(f"  {r}: {resp.status}, dark_logo={has_dark_logo}, dark_ver={has_ver}, white_ver={has_light}")
            assert resp.status == 200
            assert has_dark_logo and has_ver and not has_light

    for css_path, marker in [
        ("/static/css/main.css?v=20261209_dark_theme_v1", "BIA UNIVERSAL PURE DARK ENGINE"),
        ("/static/css/dropdown_nav.css?v=20261209_dark_theme_v1", "background: #252732 !important"),
    ]:
        url = f"http://127.0.0.1:{port}{css_path}"
        with urllib.request.urlopen(url, timeout=5) as resp:
            css = resp.read().decode("utf-8", errors="replace")
            has_marker = marker in css
            has_white_engine = "WHITE & BLACK LIGHT THEME" in css
            print(f"  {css_path}: {resp.status}, marker={has_marker}, white_engine={has_white_engine}")
            assert resp.status == 200
            assert has_marker and not has_white_engine

print("ALL CHECKS PASSED")
