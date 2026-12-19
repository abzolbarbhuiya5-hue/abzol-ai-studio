
import streamlit as st
import tempfile
import os

from story_engine import split_story_into_scenes
from image_generator import create_scene_image
from voice_generator import generate_voice
from auto_video import create_story_video


def main():

    st.set_page_config(
        page_title="ABZOL AI STUDIO",
        page_icon="🎬",
        layout="wide"
    )

    st.title("🎬 ABZOL AI STUDIO")
    st.caption("Automatic Story Video Maker")

    script = st.text_area(
        "Paste Your Complete Story",
        height=250
    )

    language = st.selectbox(
        "Voice Language",
        ["Hindi", "Bengali", "English"]
    )

    gender = st.selectbox(
        "Voice",
        ["Male", "Female"]
    )

    video_format = st.selectbox(
        "Video Format",
        ["9:16", "16:9"]
    )

    max_scenes = st.slider(
        "Maximum Scenes",
        1, 20, 8
    )

    if st.button("Generate My Video"):

        if not script.strip():
            st.warning("Please enter your story.")
            return

        try:
            with tempfile.TemporaryDirectory() as folder:

                progress = st.progress(0)
                status = st.empty()

                status.write("Creating scenes...")

                scenes = split_story_into_scenes(
                    script,
                    max_scenes=max_scenes
                )

                images = []

                for i, scene in enumerate(scenes):

                    path = os.path.join(
                        folder,
                        f"scene_{i}.png"
                    )

                    create_scene_image(
                        scene["text"],
                        path,
                        i + 1
                    )

                    images.append(path)

                progress.progress(35)

                status.write("Generating voice...")

                audio = os.path.join(
                    folder,
                    "voice.mp3"
                )

                generate_voice(
                    script,
                    language,
                    gender,
                    audio
                )

                progress.progress(70)

                status.write("Making final video...")

                output = os.path.join(
                    folder,
                    "abzol_video.mp4"
                )

                create_story_video(
                    images,
                    audio,
                    output,
                    video_format
                )

                progress.progress(100)

                with open(output, "rb") as file:
                    video = file.read()

                st.success("Video created!")

                st.video(video)

                st.download_button(
                    "Download MP4",
                    video,
                    "abzol_video.mp4",
                    mime="video/mp4"
                )

        except Exception as error:
            st.error("Something went wrong.")
            st.code(str(error))


if __name__ == "__main__":
    main()
    
