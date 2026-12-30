import glob, os
from PIL import Image, ImageDraw, ImageFont, ImageOps

src_dir = r"C:\Users\Arfath.khan\Downloads\CORPORATE\CORPORATE"
files = sorted(glob.glob(os.path.join(src_dir, "*.JPG")) + glob.glob(os.path.join(src_dir, "*.jpg")))
print(f"Found {len(files)} images")

cols = 4
rows = 5
per_sheet = cols * rows
cell_w, cell_h = 360, 260

for s_idx in range(0, len(files), per_sheet):
    chunk = files[s_idx:s_idx + per_sheet]
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (20, 20, 26))
    draw = ImageDraw.Draw(sheet)
    for i, path in enumerate(chunk):
        r, c = divmod(i, cols)
        x, y = c * cell_w, r * cell_h
        try:
            with Image.open(path) as im:
                im = ImageOps.exif_transpose(im)
                orig_sz = im.size
                im.thumbnail((cell_w - 16, cell_h - 42), Image.Resampling.LANCZOS)
                sheet.paste(im, (x + 8, y + 8))
        except Exception as e:
            orig_sz = (0, 0)
            print(f"Err {path}: {e}")
        name = os.path.basename(path)
        label = f"{name} ({orig_sz[0]}x{orig_sz[1]})"
        draw.text((x + 10, y + cell_h - 26), label, fill=(240, 240, 245))
    out_path = f"scratch/corp_sheet_{s_idx // per_sheet + 1}.jpg"
    sheet.save(out_path, quality=88)
    print(f"Saved {out_path}")
