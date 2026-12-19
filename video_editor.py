
import subprocess
import os
import imageio_ffmpeg


def create_video(
    image_files,
    audio_file,
    output_file,
    video_format="16:9",
    fps=24
):
    if not image_files:
        raise ValueError("No scene images provided")

    if not os.path.exists(audio_file):
        raise FileNotFoundError("Audio file not found")

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    width, height = (
        (1080, 1920)
        if video_format == "9:16"
        else (1920, 1080)
    )

    command = [
        ffmpeg,
        "-y",
        "-loop", "1",
        "-i", image_files[0],
        "-i", audio_file,
        "-vf",
        f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2",
        "-r", str(fps),
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-shortest",
        output_file
    ]

    subprocess.run(
        command,
        check=True,
        capture_output=True,
        timeout=600
    )

    return output_file
  
