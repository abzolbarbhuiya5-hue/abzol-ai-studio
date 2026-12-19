

import streamlit as st
import tempfile
import os

from character_generator import create_character_prompt
from voice_generator import generate_voice
from video_editor import create_video


def main():

    st.set_page_config(
        page_title="ABZOL AI STUDIO",
        page_icon="🎬",
        layout="wide"
    )

    st.title("🎬 ABZOL AI STUDIO")
    st.caption("Your Animated Story Creation Studio")

    tab1, tab2, tab3 = st.tabs([
        "🎭 Character",
        "🎙️ Voice",
        "🎬 Video"
    ])

    with tab1:
        st.header("AI Character Designer")

        name = st.text_input("Character Name")
        age = st.text_input("Character Age")
        appearance = st.text_area(
            "Character Appearance"
        )

        style = st.selectbox(
            "Animation Style",
            ["2D Cartoon", "Realistic 2D", "Anime"]
        )

        if st.button("Create Character Prompt"):

            if name and appearance:
                prompt = create_character_prompt(
                    name, age, appearance, style
                )

                st.code(prompt)

                st.download_button(
                    "Download Character Prompt",
                    prompt,
                    "character_prompt.txt"
                )
            else:
                st.warning("Enter character details.")

    with tab2:
        st.header("AI Voice Generator")

        language = st.selectbox(
            "Language",
            [
                "Hindi",
                "Bengali",
                "English",
                "Brazilian Portuguese"
            ]
        )

        gender = st.selectbox(
            "Voice",
            ["Male", "Female"]
        )

        script = st.text_area(
            "Enter Story or Dialogue",
            height=180
        )

        if st.button("Generate Voice"):

            if not script.strip():
                st.warning("Enter your story.")

            else:
                path = None

                try:
                    with tempfile.NamedTemporaryFile(
                        suffix=".mp3",
                        delete=False
                    ) as f:
                        path = f.name

                    with st.spinner("Generating voice..."):
                        generate_voice(
                            script,
                            language,
                            gender,
                            path
                        )

                    with open(path, "rb") as f:
                        audio = f.read()

                    st.audio(audio)

                    st.download_button(
                        "Download MP3",
                        audio,
                        "abzol_voice.mp3",
                        mime="audio/mpeg"
                    )

                except Exception:
                    st.error("Voice generation failed.")

                finally:
                    if path and os.path.exists(path):
                        os.remove(path)

    with tab3:
        st.header("Basic Video Creator")

        image = st.file_uploader(
            "Upload Scene Image",
            type=["png", "jpg", "jpeg"]
        )

        audio = st.file_uploader(
            "Upload Voice MP3",
            type=["mp3"]
        )

        video_format = st.selectbox(
            "Video Format",
            ["16:9", "9:16"]
        )

        if st.button("Create Basic Video"):

            if not image or not audio:
                st.warning(
                    "Upload an image and an audio file."
                )

            else:
                image_path = None
                audio_path = None
                output_path = None

                try:
                    with tempfile.TemporaryDirectory() as folder:

                        image_path = os.path.join(
                            folder, "scene.png"
                        )
                        audio_path = os.path.join(
                            folder, "voice.mp3"
                        )
                        output_path = os.path.join(
                            folder, "abzol_video.mp4"
                        )

                        with open(image_path, "wb") as f:
                            f.write(image.getvalue())

                        with open(audio_path, "wb") as f:
                            f.write(audio.getvalue())

                        with st.spinner("Creating video..."):
                            create_video(
                                [image_path],
                                audio_path,
                                output_path,
                                video_format
                            )

                        with open(output_path, "rb") as f:
                            video = f.read()

                        st.video(video)

                        st.download_button(
                            "Download MP4",
                            video,
                            "abzol_video.mp4",
                            mime="video/mp4"
                        )

                except Exception:
                    st.error("Video creation failed.")


if __name__ == "__main__":
    main()
    
