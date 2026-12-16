
import streamlit as st

st.set_page_config(
    page_title="ABZOL AI STUDIO",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 ABZOL AI STUDIO")
st.caption("Your AI Animated Story Creator")

st.sidebar.title("⚙️ Settings")

style = st.sidebar.selectbox(
    "Animation Style",
    ["2D Cartoon", "Realistic 2D", "Anime"]
)

language = st.sidebar.selectbox(
    "Voice Language",
    ["Hindi", "Bengali", "English"]
)

duration = st.sidebar.selectbox(
    "Video Duration",
    ["1 Minute", "3 Minutes", "5 Minutes",
     "10 Minutes", "30 Minutes", "1 Hour", "2 Hours"]
)

st.subheader("📝 Your Story Script")

script = st.text_area(
    "Enter your story here",
    height=220,
    placeholder="Write your complete story..."
)

st.subheader("🎨 Video Settings")

ratio = st.selectbox(
    "Video Format",
    ["16:9 YouTube Long Video", "9:16 YouTube Shorts"]
)

voice = st.selectbox(
    "Voice Type",
    ["Male Voice", "Female Voice"]
)

if st.button("🚀 Generate AI Video"):
    if script.strip():
        st.info("Your project settings are ready!")
        st.write("Animation:", style)
        st.write("Language:", language)
        st.write("Duration:", duration)
        st.write("Format:", ratio)
        st.write("Voice:", voice)
        st.warning("AI generation engine will be connected in the next stages.")
    else:
        st.error("Please enter your story script.")

st.divider()
st.caption("© ABZOL AI STUDIO")
