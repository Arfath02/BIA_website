import re, urllib.request

routes = [
    "/", "/story", "/quality", "/certifications",
    "/fabrics", "/innovation", "/ecosystem",
    "/responsibility", "/people", "/contact",
]

for port in (5000, 5010):
    for r in routes:
        url = f"http://127.0.0.1:{port}{r}"
        with urllib.request.urlopen(url, timeout=5) as resp:
            html = resp.read().decode("utf-8", errors="replace")
            m = re.search(r'<nav class="nav"[\s\S]*?</nav>', html)
            assert m, f"No nav found on {url}"
            nav_html = m.group(0)
            assert 'href="/contact"' in nav_html and '>CONNECT<' in nav_html
            assert "linkedin" not in nav_html.lower()
            assert "youtube" not in nav_html.lower()
            assert nav_html.count('<path d="M1 1l4 4 4-4"/>') == 3
            assert "20261209_shahi_nav_v3" in html
            if r == "/contact":
                assert 'class="nav-direct-link active"' in nav_html
            print(f"Port {port} {r}: {resp.status} OK")

print("ALL CONNECT NAV CHECKS PASSED")
