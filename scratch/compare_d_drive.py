import filecmp, os, glob

base1 = r"c:\Users\Arfath.khan\Downloads\bia-website-code\bia-handoff"
base2 = r"D:\BIA_Website_Creation"

for sub in ["static/css/main.css", "static/css/dropdown_nav.css", "static/js/main.js", "app.py"]:
    p1 = os.path.join(base1, sub)
    p2 = os.path.join(base2, sub)
    same = filecmp.cmp(p1, p2, shallow=False) if os.path.exists(p1) and os.path.exists(p2) else False
    print(f"{sub}: same={same}")

for p1 in sorted(glob.glob(os.path.join(base1, "templates", "*.html"))):
    name = os.path.basename(p1)
    p2 = os.path.join(base2, "templates", name)
    same = filecmp.cmp(p1, p2, shallow=False) if os.path.exists(p2) else False
    if not same:
        print(f"templates/{name}: DIFFERS")
print("Done comparing templates.")
