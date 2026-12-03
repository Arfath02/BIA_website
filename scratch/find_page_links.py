import glob, re

files = glob.glob('templates/*.html')

for path in files:
    if 'mock.html' in path: continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    inside_matches = len(re.findall(r'href=[\'"][^\'"]*inside[^\'"]*[\'"]', content, re.IGNORECASE))
    stories_matches = len(re.findall(r'href=[\'"][^\'"]*stories[^\'"]*[\'"]', content, re.IGNORECASE))
    
    print(f"{path}: /inside count={inside_matches}, /stories count={stories_matches}")
