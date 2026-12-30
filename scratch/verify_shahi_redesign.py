import re, urllib.request

routes = [
    "/", "/story", "/quality", "/certifications",
    "/fabrics", "/innovation", "/ecosystem",
    "/responsibility", "/people", "/contact",
]

for port in (5000, 5010):
    print(f"=== Checking Port {port} ===")
    for r in routes:
        url = f"http://127.0.0.1:{port}{r}"
        with urllib.request.urlopen(url, timeout=5) as resp:
            html = resp.read().decode("utf-8", errors="replace")
            assert resp.status == 200
            m = re.search(r'<nav class="nav"[\s\S]*?</nav>', html)
            assert m, f"Missing nav on {url}"
            nav = m.group(0)
            for lbl in ("HOME", "WHO WE ARE", "WHAT WE DO", "SUSTAINABILITY", "CONNECT"):
                assert lbl in nav, f"Missing '{lbl}' in nav on {url}"
            for old in ("DISCOVER", "CREATE", "IMPACT"):
                assert old not in nav, f"Old label '{old}' found in nav on {url}"
            assert "20261209_shahi_redesign_v6" in html, f"Missing v6 tag on {url}"

            if r == "/":
                assert 'class="shahi-shell"' in html
                assert 'class="shahi-rail"' in html
                assert 'id="capabilities"' in html
                assert "circular-knitting-4k.jpg" in html
                assert "dyeing_hall_4k.jpg" in html
                assert "color_lab_testing_4k.jpg" in html
                assert 'id="film"' in html
                assert 'id="partner-cta"' in html
        print(f"  {r}: 200 OK")

    for asset in (
        "/static/assets/circular-knitting-4k.jpg",
        "/static/assets/dyeing_hall_4k.jpg",
        "/static/assets/color_lab_testing_4k.jpg",
        "/static/css/main.css?v=20261209_shahi_redesign_v6",
        "/static/js/main.js?v=20261209_shahi_redesign_v6",
    ):
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{asset}", timeout=5) as resp:
            assert resp.status == 200
            if asset.endswith(".css") or "main.css" in asset:
                body = resp.read().decode("utf-8", errors="replace")
                assert ".shahi-shell" in body and ".cap-metrics-row" in body
            elif "main.js" in asset:
                body = resp.read().decode("utf-8", errors="replace")
                assert "shahi-rail-link" in body
        print(f"  {asset}: 200 OK")

print("ALL SHAHI REDESIGN CHECKS PASSED")
