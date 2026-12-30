import urllib.request

assets = [
    "/people",
    "/static/css/main.css?v=20261210_people_creative_v7",
    "/static/js/main.js?v=20261210_people_creative_v7",
    "/static/assets/warp_knitting_hall_4k.jpg",
    "/static/assets/color_lab_testing_4k.jpg",
    "/static/assets/circular-knitting-4k.jpg",
    "/static/assets/dyeing_hall_4k.jpg",
    "/static/assets/hero-people-clean-hd.jpg",
    "/static/assets/ecosystem-classic-floor.jpg",
]

for port in (5000, 5010):
    print(f"=== Port {port} ===")
    for path in assets:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=5) as resp:
            assert resp.status == 200
            if path == "/people":
                html = resp.read().decode("utf-8", errors="replace")
                assert 'id="lifeExplorer"' in html
                assert 'id="lifeFeatureStage"' in html
                assert 'class="life-bento-grid reveal"' in html
                assert "20261210_people_creative_v7" in html
                for pid in ("learning", "women", "safety", "growth", "celebrating", "community"):
                    assert f'id="{pid}"' in html
            elif "main.css" in path:
                css = resp.read().decode("utf-8", errors="replace")
                assert ".life-showcase-grid" in css and ".life-bento-grid" in css
            elif "main.js" in path:
                js = resp.read().decode("utf-8", errors="replace")
                assert "renderLifePillar" in js
        print(f"  {path}: 200 OK")

print("ALL PEOPLE CREATIVE CHECKS PASSED")
