import subprocess

diff = subprocess.check_output(["git", "diff", "static/css/main.css"], text=True, encoding="utf-8", errors="replace")
for line in diff.splitlines():
    if line.startswith("@@"):
        print(line)
