
from PIL import Image, ImageDraw, ImageFont
import os
import textwrap


def create_scene_image(
    scene_text,
    output_path,
    scene_number=1,
    width=720,
    height=1280
):
    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    image = Image.new(
        "RGB",
        (width, height),
        (30, 38, 65)
    )

    draw = ImageDraw.Draw(image)

    draw.rectangle(
        (0, 0, width, height // 2),
        fill=(65, 91, 130)
    )

    draw.rectangle(
        (0, height // 2, width, height),
        fill=(35, 48, 75)
    )

    draw.ellipse(
        (width - 180, 100, width - 70, 210),
        fill=(255, 205, 120)
    )

    try:
        font = ImageFont.truetype(
            "DejaVuSans.ttf", 30
        )
        small_font = ImageFont.truetype(
            "DejaVuSans.ttf", 23
        )
    except OSError:
        font = ImageFont.load_default()
        small_font = font

    draw.text(
        (35, 35),
        f"SCENE {scene_number}",
        fill="white",
        font=font
    )

    wrapped = textwrap.fill(
        scene_text,
        width=34
    )

    draw.multiline_text(
        (35, height // 2 + 80),
        wrapped,
        fill="white",
        font=small_font,
        spacing=14
    )

    image.save(output_path)
    return output_path
    
