
import re
import math


def split_story_into_scenes(
    script,
    max_scenes=12,
    words_per_scene=55
):
    """
    Split a story into scenes using paragraphs
    and sentence boundaries. No API required.
    """

    if not isinstance(script, str) or not script.strip():
        raise ValueError("Please enter a story script.")

    max_scenes = max(1, min(int(max_scenes), 30))
    words_per_scene = max(10, int(words_per_scene))

    paragraphs = [
        p.strip()
        for p in re.split(r"\n\s*\n", script.strip())
        if p.strip()
    ]

    units = []

    for paragraph in paragraphs:
        sentences = re.split(
            r"(?<=[.!?।！？])\s+",
            paragraph
        )

        for sentence in sentences:
            sentence = sentence.strip()

            if not sentence:
                continue

            words = sentence.split()

            if len(words) <= words_per_scene:
                units.append(sentence)
            else:
                for start in range(0, len(words), words_per_scene):
                    units.append(
                        " ".join(
                            words[start:start + words_per_scene]
                        )
                    )

    if not units:
        raise ValueError("Could not create scenes from the script.")

    if len(units) > max_scenes:
        group_size = math.ceil(len(units) / max_scenes)
        grouped_units = []

        for start in range(0, len(units), group_size):
            grouped_units.append(
                " ".join(units[start:start + group_size])
            )

        units = grouped_units

    scenes = []

    for index, scene_text in enumerate(units, start=1):
        scenes.append({
            "scene_number": index,
            "text": scene_text,
            "visual_prompt": build_scene_prompt(scene_text)
        })

    return scenes


def build_scene_prompt(scene_text, style="2D Cartoon"):
    return f"""
Create a cinematic {style} animated scene.

Story moment:
{scene_text}

Visual requirements:
- Show the story moment clearly.
- Use expressive characters and backgrounds.
- Keep character appearance consistent
  throughout all scenes.
- Use detailed backgrounds.
- No written text.
- No watermark.
- Not 3D.
""".strip()
