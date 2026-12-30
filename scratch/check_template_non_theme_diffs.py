import subprocess

diff = subprocess.check_output(["git", "diff", "templates/"], text=True, encoding="utf-8", errors="replace")
cur_file = ""
for line in diff.splitlines():
    if line.startswith("diff --git"):
        cur_file = line
        print(f"\n=== {cur_file} ===")
    elif (line.startswith("+") and not line.startswith("+++")) or (line.startswith("-") and not line.startswith("---")):
        if any(tok in line for tok in ["?v=", "bia_logo"]):
            continue
        print(line)
