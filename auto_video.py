
import os
import subprocess
import imageio_ffmpeg


def create_story_video(
    image_files,
    audio_file,
    output_file,
    video_format="9:16"
):
    if not image_files:
        raise ValueError("No scene images found.")

    if not os.path.exists(audio_file):
        raise FileNotFoundError("Voice audio not found.")

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    if video_format == "9:16":
        width, height = 720, 1280
    else:
        width, height = 1280, 720

    command = [ffmpeg, "-y"]

    for image_path in image_files:
        command.extend([
            "-loop", "1",
            "-t", "5",
            "-i", image_path
        ])

    audio_index = len(image_files)

    command.extend([
        "-i", audio_file,
        "-filter_complex",
        (
            f"concat=n={len(image_files)}:v=1:a=0,"
            f"scale={width}:{height}:"
            "force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,"
            "format=yuv420p[v]"
        ),
        "-map", "[v]",
        "-map", f"{audio_index}:a",
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-c:a", "aac",
        "-shortest",
        output_file
    ])

    subprocess.run(
        command,
        check=True,
        capture_output=True,
        timeout=600
    )

    return output_file
  
