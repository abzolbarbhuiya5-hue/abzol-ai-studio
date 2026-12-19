
import subprocess
import tempfile
import os
import imageio_ffmpeg


VOICES = {
    "Hindi": {
        "Male": "hi-IN-MadhurNeural",
        "Female": "hi-IN-SwaraNeural"
    },
    "Bengali": {
        "Male": "bn-IN-BashkarNeural",
        "Female": "bn-IN-TanishaaNeural"
    },
    "English": {
        "Male": "en-US-GuyNeural",
        "Female": "en-US-JennyNeural"
    },
    "Brazilian Portuguese": {
        "Male": "pt-BR-AntonioNeural",
        "Female": "pt-BR-FranciscaNeural"
    }
}


def split_text(text, limit=3000):
    sentences = text.replace("\n", " ").split(". ")
    chunks = []
    current = ""

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        if len(current) + len(sentence) + 2 > limit:
            if current:
                chunks.append(current)
            current = sentence
        else:
            current = (
                current + ". " + sentence
                if current else sentence
            )

    if current:
        chunks.append(current)

    return chunks


def generate_voice(text, language, gender, output_path):

    if language not in VOICES:
        raise ValueError("Unsupported language")

    if gender not in VOICES[language]:
        raise ValueError("Unsupported voice")

    if not text.strip():
        raise ValueError("Story text is empty")

    voice = VOICES[language][gender]
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    temp_dir = tempfile.mkdtemp()
    audio_parts = []

    try:
        chunks = split_text(text)

        for index, chunk in enumerate(chunks):

            part_path = os.path.join(
                temp_dir, f"part_{index}.mp3"
            )

            subprocess.run(
                [
                    "edge-tts",
                    "--voice", voice,
                    "--text", chunk,
                    "--write-media", part_path
                ],
                check=True,
                capture_output=True,
                timeout=180
            )

            audio_parts.append(part_path)

        if len(audio_parts) == 1:
            os.replace(audio_parts[0], output_path)

        else:
            concat_file = os.path.join(
                temp_dir, "files.txt"
            )

            with open(concat_file, "w") as file:
                for path in audio_parts:
                    file.write(
                        "file '" + path + "'\n"
                    )

            subprocess.run(
                [
                    ffmpeg,
                    "-y",
                    "-f", "concat",
                    "-safe", "0",
                    "-i", concat_file,
                    "-c", "copy",
                    output_path
                ],
                check=True,
                capture_output=True,
                timeout=600
            )

        return output_path

    finally:
        import shutil
        shutil.rmtree(temp_dir, ignore_errors=True)
        
