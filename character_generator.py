
def create_character_prompt(
    name,
    age,
    appearance,
    animation_style
):
    prompt = f"""
Create a professional animated character.

Character name: {name}
Age: {age}
Appearance: {appearance}
Animation style: {animation_style}

Requirements:
- Full body character design.
- Clear facial features.
- Consistent hairstyle.
- Consistent clothes and colors.
- Expressive face.
- Professional animation quality.
- Clean background.
- No text or watermark.
- Keep the same character identity
  in every scene.
"""
    return prompt.strip()


def create_scene_prompt(
    character_prompt,
    scene_description,
    background
):
    prompt = f"""
CHARACTER REFERENCE:
{character_prompt}

SCENE DESCRIPTION:
{scene_description}

BACKGROUND:
{background}

Keep the character's face,
hairstyle, clothes and appearance
consistent with the reference.

Create a cinematic 2D animated scene.
"""
    return prompt.strip()
  
