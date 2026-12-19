
import streamlit as st
import subprocess
import tempfile
import os
import re

st.set_page_config(
    page_title="ABZOL AI STUDIO",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 ABZOL AI STUDIO")
st.caption("Your Complete AI Story Creation Studio")

st.sidebar.title("⚙️ Project Settings")

style = st.sidebar.selectbox(
    "Animation Style",
    ["2D Cartoon", "Realistic 2D", "Anime"]
)

language = st.sidebar.selectbox(
    "Voice Language",
    ["Hindi", "Bengali", "English", "Brazilian Portuguese"]
)

duration = st.sidebar.selectbox(
    "Video Duration",
    ["1 Minute", "3 Minutes", "5 Minutes",
     "10 Minutes", "30 Minutes", "1 Hour", "2 Hours"]
)

ratio = st.sidebar.selectbox(
    "Video Format",
    ["16:9 YouTube", "9:16 Shorts"]
)

st.header("📝 Story Script")

script = st.text_area(
    "Write your complete story",
    height=220,
    placeholder="Write your story here..."
)

st.header("🎭 Character Settings")

character = st.text_input(
    "Main Character Name",
    placeholder="Example: Ayesha"
)

appearance = st.text_area(
    "Character Appearance",
    placeholder="Describe face, hair, clothes and age..."
)

st.header("🎞️ AI Scene Generator")

if st.button("✨ Generate Story Scenes", type="primary"):

    if not script.strip():
        st.warning("Please enter your story first.")

    else:
        sentences = re.split(
            r'(?<=[.!?।])\s+|\n+',
            script.strip()
        )

        sentences = [s.strip() for s in sentences if s.strip()]

        scenes = [
            sentences[i:i+3]
            for i in range(0, len(sentences), 3)
        ]

        st.session_state["scenes"] = scenes
        st.session_state["story"] = script

        st.success(f"{len(scenes)} Story Scenes Created!")

if "scenes" in st.session_state:

    st.subheader("🎬 Your Storyboard")

    for index, scene in enumerate(
        st.session_state["scenes"], 1
    ):
        with st.expander(f"Scene {index}", expanded=True):

            st.write("🎭 Character:", character or "Main Character")
            st.write("🎨 Animation:", style)
            st.write("🌄 Background: Based on story scene")
            st.write("🎬 Action: Based on story dialogue")

            st.write("🗣️ Dialogue:")

            for sentence in scene:
                st.write("•", sentence)

            st.write("🖼️ Visual Prompt:")

            prompt = (
                f"{style} animation, {character}, "
                f"{appearance}. Scene: "
                + " ".join(scene)
                + ". Consistent character appearance, "
                "cinematic background, expressive emotions."
            )

            st.code(prompt)

    storyboard_text = ""

    for index, scene in enumerate(
        st.session_state["scenes"], 1
    ):
        storyboard_text += (
            f"\nSCENE {index}\n"
            + "\n".join(scene)
            + "\n"
        )

    st.download_button(
        "⬇️ Download Storyboard",
        storyboard_text,
        file_name="abzol_storyboard.txt"
    )

st.divider()

st.header("🎙️ AI Voice Generator")

gender = st.radio(
    "Voice Type",
    ["Male", "Female"],
    horizontal=True
)

voices = {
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

if st.button("🎤 Generate AI Voice"):

    if not script.strip():
        st.warning("Enter your story first.")

    elif len(script) > 5000:
        st.warning("Please use up to 5000 characters.")

    else:
        audio_path = None

        try:
            with tempfile.NamedTemporaryFile(
                suffix=".mp3", delete=False
            ) as audio:
                audio_path = audio.name

            with st.spinner("Generating voice..."):

                subprocess.run(
                    [
                        "edge-tts",
                        "--voice", voices[language][gender],
                        "--text", script,
                        "--write-media", audio_path
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                    timeout=180
                )

            with open(audio_path, "rb") as f:
                audio_bytes = f.read()

            st.success("Voice generated!")
            st.audio(audio_bytes, format="audio/mp3")

            st.download_button(
                "⬇️ Download Voice",
                audio_bytes,
                file_name="abzol_voice.mp3",
                mime="audio/mpeg"
            )

        except Exception:
            st.error("Voice generation failed. Please try again.")

        finally:
            if audio_path and os.path.exists(audio_path):
                os.remove(audio_path)

st.divider()

st.header("🎥 Final Video")

st.write("Animation:", style)
st.write("Duration:", duration)
st.write("Format:", ratio)

st.info(
    "Storyboard and voice planning are available. "
    "Actual AI image animation, lip sync and final "
    "video rendering will be connected in later stages."
)

st.caption("© ABZOL AI STUDIO")
