import glob, os, urllib.request

routes = [
    "/", "/story", "/quality", "/certifications",
    "/fabrics", "/innovation", "/ecosystem",
    "/responsibility", "/people", "/contact",
]

corp_imgs = sorted(
    f"/static/assets/corporate/{os.path.basename(p)}"
    for p in glob.glob("static/assets/corporate/*.jpg")
)
assert len(corp_imgs) == 23, f"Expected 23 corp images, found {len(corp_imgs)}"

for port in (5000, 5010):
    print(f"=== Port {port} ===")
    for r in routes:
        url = f"http://127.0.0.1:{port}{r}"
        with urllib.request.urlopen(url, timeout=5) as resp:
            html = resp.read().decode("utf-8", errors="replace")
            assert resp.status == 200
            assert "20261212_corp_v10" in html, f"Missing v10 cache version on {url}"
            if r != "/story":
                assert "/static/assets/corporate/" in html, f"No corporate image found on {url}"
            else:
                assert "/static/assets/corporate/corp-hq-building.jpg" in html
        print(f"  {r}: 200 OK")

    for img_url in corp_imgs:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{img_url}", timeout=5) as resp:
            assert resp.status == 200 and int(resp.headers.get("Content-Length", "0")) > 10000
    print(f"  All {len(corp_imgs)} corporate images: 200 OK")

    for bundle, needle in [
        ("/static/css/main.css?v=20261212_corp_v10", "corporate/corp-hq-campus.jpg"),
        ("/static/js/main.js?v=20261212_corp_v10", "corporate/corp-merchandising.jpg"),
    ]:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{bundle}", timeout=5) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            assert resp.status == 200 and needle in body
        print(f"  {bundle}: 200 OK")

print("ALL CORPORATE IMAGE CHECKS PASSED")
