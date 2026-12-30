import subprocess, glob, re

files = [
    "static/css/main.css",
    "templates/certifications.html",
    "templates/contact.html",
    "templates/ecosystem.html",
    "templates/fabrics.html",
    "templates/index.html",
    "templates/innovation.html",
    "templates/inside.html",
    "templates/people.html",
    "templates/quality.html",
    "templates/responsibility.html",
    "templates/stories.html",
    "templates/story.html",
]

for rel in files:
    data = subprocess.check_output(["git", "show", f"HEAD:{rel}"])
    with open(rel, "wb") as f:
        f.write(data)
    print(f"Restored {rel} ({len(data)} bytes)")
