
import streamlit as st
import subprocess
import tempfile
import os

st.set_page_config(
    page_title="ABZOL AI STUDIO",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 ABZOL AI STUDIO")
st.caption("Create Animated Stories With AI")

st.sidebar.title("⚙️ Video Settings")

style = st.sidebar.selectbox(
    "Animation Style",
    ["2D Cartoon", "Realistic 2D", "Anime"]
)

language = st.sidebar.selectbox(
    "Voice Language",
    ["Hindi", "Bengali", "English",
     "Brazilian Portuguese"]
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

st.header("📝 Your Story Script")

script = st.text_area(
    "Enter your story",
    height=220,
    placeholder="Write your complete story here..."
)

st.header("🎙️ AI Voice Generator")

gender = st.radio(
    "Choose Voice",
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

st.write("Selected Language:", language)
st.write("Selected Voice:", gender)

if st.button("🎤 Generate AI Voice", type="primary"):

    if not script.strip():
        st.warning("Please write your story first.")

    elif len(script) > 5000:
        st.warning("For now, please use up to 5000 characters.")

    else:
        voice = voices[language][gender]

        with st.spinner("Generating your AI voice..."):
            try:
                with tempfile.NamedTemporaryFile(
                    suffix=".mp3",
                    delete=False
                ) as audio:
                    audio_path = audio.name

                subprocess.run(
                    [
                        "edge-tts",
                        "--voice", voice,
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

                st.success("AI Voice Generated Successfully!")
                st.audio(audio_bytes, format="audio/mp3")

                st.download_button(
                    "⬇️ Download MP3 Voice",
                    data=audio_bytes,
                    file_name="abzol_ai_voice.mp3",
                    mime="audio/mpeg"
                )

            except Exception as e:
                st.error("Voice generation failed. Please try again.")
                st.caption(str(e)[:500])

            finally:
                if "audio_path" in locals():
                    if os.path.exists(audio_path):
                        os.remove(audio_path)

st.divider()

st.header("🎬 Video Project Settings")

st.write("Animation:", style)
st.write("Duration:", duration)
st.write("Format:", ratio)

st.info(
    "AI Animation and automatic video editing "
    "will be connected in the next development stage."
)

st.caption("© ABZOL AI STUDIO")
