import glob, re

# Global asset path replacements across templates
replacements_per_file = {
    "templates/index.html": [
        ("assets/circular-knitting-4k.jpg", "assets/corporate/corp-hq-facade.jpg"),
        ("<span>01 · CIRCULAR KNITTING HALL</span>", "<span>01 · AL MAFRAQ HEADQUARTERS</span>"),
        ("assets/dyeing_hall_4k.jpg", "assets/corporate/corp-showroom-swatches.jpg"),
        ("<span>02 · AUTOMATED DYEING &amp; FINISHING</span>", "<span>02 · COLOR &amp; SWATCH ARCHIVE</span>"),
        ("assets/color_lab_testing_4k.jpg", "assets/corporate/corp-showroom-polos.jpg"),
        ("<span>03 · ACCREDITED TESTING LAB</span>", "<span>03 · FINISHED GARMENT ARCHIVE</span>"),
        ("assets/bottom-banner-clean-hd.jpg", "assets/corporate/corp-bia-emblem.jpg"),
        ("rgba(12, 12, 14, 0.40) 0%, rgba(16, 14, 16, 0.48) 100%", "rgba(12, 12, 16, 0.70) 0%, rgba(16, 14, 18, 0.78) 100%"),
    ],
    "templates/story.html": [
        ("assets/hero-our-story-clean-hd.jpg", "assets/corporate/corp-hq-building.jpg"),
    ],
    "templates/quality.html": [
        ("assets/fabric_product_04.jpg", "assets/corporate/corp-hq-glass.jpg"),
    ],
    "templates/certifications.html": [
        ("assets/hero-factory-floor-hd.jpg", "assets/corporate/corp-hq-campus.jpg"),
    ],
    "templates/fabrics.html": [
        ("assets/hero-fabrics-clean-hd.jpg", "assets/corporate/corp-showroom-lounge.jpg"),
        ("assets/fabric_product_01.jpg", "assets/corporate/corp-showroom-swatches.jpg"),
        ("assets/fabric_product_02.jpg", "assets/corporate/corp-showroom-polos.jpg"),
        ("assets/fabric_product_03.jpg", "assets/corporate/corp-gallery-drapes.jpg"),
        ("assets/fabric_product_04.jpg", "assets/corporate/corp-showroom-hoodies.jpg"),
        ("assets/fabric_product_05.jpg", "assets/corporate/corp-showroom-carousel.jpg"),
        ("assets/fabric_product_06.jpg", "assets/corporate/corp-gallery-corridor.jpg"),
        ("assets/stage-knit.png", "assets/corporate/corp-hq-facade.jpg"),
        ("assets/stage-colour.png", "assets/corporate/corp-showroom-swatches.jpg"),
        ("assets/stage-finish.png", "assets/corporate/corp-studio-redchair.jpg"),
        ("assets/fabric_test_pad_mangle_hd.jpg", "assets/corporate/corp-merchandising.jpg"),
        ("assets/stage-yarn.png", "assets/corporate/corp-showroom-lounge.jpg"),
        ("assets/stage-fabric.png", "assets/corporate/corp-showroom-polos.jpg"),
    ],
    "templates/innovation.html": [
        ("assets/hero-innovation-clean-hd.jpg", "assets/corporate/corp-showroom-hoodies.jpg"),
    ],
    "templates/ecosystem.html": [
        ("assets/hero-ecosystem-women-hd.jpg", "assets/corporate/corp-showroom-carousel.jpg"),
        ("assets/warp_knitting_hall_4k.jpg", "assets/corporate/corp-hq-facade.jpg"),
        ("assets/stage-knit.png", "assets/corporate/corp-gallery-drapes.jpg"),
        ("assets/dyeing_hall_hd.jpg", "assets/corporate/corp-showroom-swatches.jpg"),
        ("assets/stage-finish.png", "assets/corporate/corp-gallery-corridor.jpg"),
        ("assets/fabric_test_labtec_stenter_hd.jpg", "assets/corporate/corp-studio-redchair.jpg"),
        ("assets/stage-fabric.png", "assets/corporate/corp-showroom-polos.jpg"),
        ("assets/stage-fashion.png", "assets/corporate/corp-showroom-carousel.jpg"),
    ],
    "templates/responsibility.html": [
        ("assets/hero-responsibility-clean-hd.jpg", "assets/corporate/corp-campus-trees.jpg"),
    ],
    "templates/people.html": [
        ("assets/hero-people-clean-hd.jpg", "assets/corporate/corp-merchandising.jpg"),
        ("assets/warp_knitting_hall_4k.jpg", "assets/corporate/corp-merchandising.jpg"),
        ("assets/color_lab_testing_4k.jpg", "assets/corporate/corp-boardroom.jpg"),
        ("assets/circular-knitting-4k.jpg", "assets/corporate/corp-dining-hall.jpg"),
        ("assets/hero-people-clean-hd.jpg", "assets/corporate/corp-reception-lobby.jpg"),
    ],
    "templates/contact.html": [
        ("assets/hero-contact-studio-hd.jpg", "assets/corporate/corp-hq-portal.jpg"),
    ],
    "templates/inside.html": [
        ("assets/hero-inside-clean-hd.jpg", "assets/corporate/corp-gallery-corridor.jpg"),
        ("assets/warp_knitting_hall_4k.jpg", "assets/corporate/corp-hq-facade.jpg"),
        ("assets/circular_knitting_hall_4k.jpg", "assets/corporate/corp-hq-building.jpg"),
        ("assets/dyeing_hall_hd.jpg", "assets/corporate/corp-showroom-swatches.jpg"),
        ("assets/hero-sample-roller-precision.jpg", "assets/corporate/corp-studio-redchair.jpg"),
        ("assets/fabric_test_labtec_stenter_hd.jpg", "assets/corporate/corp-boardroom.jpg"),
        ("assets/fabric_test_pad_mangle_hd.jpg", "assets/corporate/corp-merchandising.jpg"),
        ("assets/classic-fashion-ecosystem-floor.jpg", "assets/corporate/corp-showroom-carousel.jpg"),
    ],
    "templates/stories.html": [
        ("assets/hero-stories-clean-hd.jpg", "assets/corporate/corp-showroom-lounge.jpg"),
        ("assets/fabric_test_pad_mangle_hd.jpg", "assets/corporate/corp-showroom-swatches.jpg"),
        ("assets/fabric_product_03.jpg", "assets/corporate/corp-showroom-polos.jpg"),
        ("assets/color_lab_testing_4k.jpg", "assets/corporate/corp-gallery-drapes.jpg"),
        ("assets/fabric_product_04.jpg", "assets/corporate/corp-showroom-lounge.jpg"),
        ("assets/hero-sample-yarn-warping.jpg", "assets/corporate/corp-gallery-corridor.jpg"),
        ("assets/fabric_product_05.jpg", "assets/corporate/corp-campus-trees.jpg"),
        ("assets/hero-sample-roller-precision.jpg", "assets/corporate/corp-studio-redchair.jpg"),
        ("assets/fabric_product_02.jpg", "assets/corporate/corp-showroom-hoodies.jpg"),
        ("assets/stage-knit.png", "assets/corporate/corp-hq-facade.jpg"),
    ],
}

# Wait: in people.html, hero-people-clean-hd.jpg appears twice (hero & accordion panel 1). Let's handle people.html cleanly so hero uses corp-merchandising.jpg and panel 1 uses corp-reception-lobby.jpg, panel 4 uses corp-campus-garden.jpg!
for rel, reps in replacements_per_file.items():
    with open(rel, "r", encoding="utf-8") as f:
        text = f.read()

    if rel == "templates/people.html":
        text = text.replace(
            "filename='assets/hero-people-clean-hd.jpg') }}?v=20261114_chapters_modal_v19",
            "filename='assets/corporate/corp-merchandising.jpg') }}?v=20261212_corp_v10",
        )
        text = text.replace(
            "filename='assets/warp_knitting_hall_4k.jpg') }}",
            "filename='assets/corporate/corp-merchandising.jpg') }}",
            1,
        )
        text = text.replace("filename='assets/hero-people-clean-hd.jpg') }}", "filename='assets/corporate/corp-reception-lobby.jpg') }}")
        text = text.replace("filename='assets/color_lab_testing_4k.jpg') }}", "filename='assets/corporate/corp-boardroom.jpg') }}")
        text = text.replace("filename='assets/circular-knitting-4k.jpg') }}", "filename='assets/corporate/corp-dining-hall.jpg') }}")
        text = text.replace("filename='assets/warp_knitting_hall_4k.jpg') }}", "filename='assets/corporate/corp-campus-garden.jpg') }}")
    else:
        for old, new in reps:
            text = text.replace(old, new)

    # Bump CSS/JS cache versions uniformly
    text = re.sub(
        r"(filename='(?:css/main\.css|css/dropdown_nav\.css|js/main\.js)'\)\s*\}\}\?v=)[^\s\"']+",
        r"\g<1>20261212_corp_v10",
        text,
    )

    with open(rel, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Updated corporate images & cache version in {rel}")
