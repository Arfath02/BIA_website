import re

with open('templates/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if 'href="/inside"' in line or 'href="/stories"' in line:
        print(f"Line {i+1}: {line.strip()}")
