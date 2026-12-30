import urllib.request

routes = [
    "/", "/story", "/quality", "/certifications",
    "/fabrics", "/innovation", "/ecosystem",
    "/responsibility", "/people", "/contact",
]

for port in (5000, 5010):
    print(f"=== Port {port} ===")
    for r in routes:
        url = f"http://127.0.0.1:{port}{r}"
        with urllib.request.urlopen(url, timeout=5) as resp:
            html = resp.read().decode("utf-8", errors="replace")
            has_home = 'class="nav-home-link' in html and '>HOME<' in html
            has_svg_chevron = html.count('<path d="M1 1l4 4 4-4"/>') == 4
            has_ver = "20261209_shahi_nav_v2" in html
            has_dark_logo = "bia_logo_dark.png" in html
            print(f"  {r}: {resp.status}, home={has_home}, svg4={has_svg_chevron}, ver={has_ver}, dark_logo={has_dark_logo}")
            assert resp.status == 200
            assert has_home and has_svg_chevron and has_ver and has_dark_logo

    with urllib.request.urlopen(f"http://127.0.0.1:{port}/static/css/dropdown_nav.css?v=20261209_shahi_nav_v2", timeout=5) as resp:
        css = resp.read().decode("utf-8", errors="replace")
        assert resp.status == 200
        assert "top: 100% !important;" in css
        assert "border-radius: 0 !important;" in css
        assert "background: #14151C !important;" in css
        print(f"  dropdown_nav.css: {resp.status} OK")

    with urllib.request.urlopen(f"http://127.0.0.1:{port}/static/js/main.js?v=20261209_shahi_nav_v2", timeout=5) as resp:
        js = resp.read().decode("utf-8", errors="replace")
        assert resp.status == 200
        assert "markActiveNavRoute" in js
        print(f"  main.js: {resp.status} OK")

print("ALL SHAHI NAV CHECKS PASSED")
