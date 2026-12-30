import os
from PIL import Image, ImageOps

SRC = r"C:\Users\Arfath.khan\Downloads\CORPORATE\CORPORATE"
DST = r"c:\Users\Arfath.khan\Downloads\bia-website-code\bia-handoff\static\assets\corporate"
os.makedirs(DST, exist_ok=True)

mapping = {
    "4E3A0575.JPG": ("corp-hq-campus.jpg", 2400),
    "4E3A4057.JPG": ("corp-hq-facade.jpg", 2200),
    "4E3A0669.JPG": ("corp-hq-building.jpg", 2200),
    "4E3A0667.JPG": ("corp-hq-glass.jpg", 2000),
    "4E3A0668.JPG": ("corp-hq-portal.jpg", 2000),
    "4E3A0541.JPG": ("corp-bia-emblem.jpg", 2200),
    "4E3A0540.JPG": ("corp-showroom-lounge.jpg", 2200),
    "4E3A0566.JPG": ("corp-showroom-swatches.jpg", 2000),
    "4E3A0542.JPG": ("corp-showroom-carousel.jpg", 2000),
    "4E3A0564.JPG": ("corp-showroom-hoodies.jpg", 2000),
    "4E3A0565.JPG": ("corp-showroom-polos.jpg", 2000),
    "4E3A0536.JPG": ("corp-gallery-drapes.jpg", 2000),
    "4E3A0538.JPG": ("corp-gallery-corridor.jpg", 2000),
    "4E3A0562.JPG": ("corp-studio-redchair.jpg", 2000),
    "4E3A0529.JPG": ("corp-boardroom.jpg", 2000),
    "4E3A0525.JPG": ("corp-exec-office.jpg", 2000),
    "4E3A0522.JPG": ("corp-exec-lounge.jpg", 2000),
    "4E3A4030.JPG": ("corp-merchandising.jpg", 2000),
    "4E3A3999.JPG": ("corp-dining-hall.jpg", 2000),
    "4E3A0573.JPG": ("corp-campus-trees.jpg", 2000),
    "4E3A0571.JPG": ("corp-campus-garden.jpg", 2000),
    "4E3A0658.JPG": ("corp-campus-residence.jpg", 2000),
    "4E3A4065.JPG": ("corp-reception-lobby.jpg", 2000),
}

for src_name, (dst_name, max_w) in mapping.items():
    src_path = os.path.join(SRC, src_name)
    dst_path = os.path.join(DST, dst_name)
    with Image.open(src_path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        if im.width > max_w:
            ratio = max_w / float(im.width)
            im = im.resize((max_w, int(im.height * ratio)), Image.Resampling.LANCZOS)
        im.save(dst_path, format="JPEG", quality=90, optimize=True, progressive=True)
    kb = round(os.path.getsize(dst_path) / 1024)
    print(f"Exported {dst_name} ({im.size[0]}x{im.size[1]}, {kb} KB)")
