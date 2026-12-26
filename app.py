import os
import json
import sys
from pathlib import Path
import streamlit as st

# Ensure project root and src directory are in Python path
sys.path.insert(0, str(Path(__file__).parent))

try:
    from src.generator import generate_storyboard
    from src.main import get_next_storyboard_filename
except ImportError:
    from generator import generate_storyboard
    from main import get_next_storyboard_filename

st.set_page_config(
    page_title="Prompt-to-Storyboard Studio",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Prompt-to-Storyboard Studio")
st.caption("Automate turning your short video ideas into structured storyboard JSON for generative video models.")

st.sidebar.header("Configuration")
aspect_ratio = st.sidebar.selectbox("Aspect Ratio", options=["16:9", "9:16"], index=0)

video_idea = st.text_area(
    "Video Idea",
    placeholder="e.g. A cybernetic cat exploring an abandoned neon rooftop garden in Neo-Tokyo",
    height=100
)

generate_btn = st.button("🚀 Generate Storyboard", type="primary")

if generate_btn:
    if not video_idea.strip():
        st.error("Please enter a video idea before generating.")
    else:
        with st.spinner("Generating detailed storyboard with Gemini..."):
            try:
                storyboard = generate_storyboard(video_idea.strip(), aspect_ratio)
                st.session_state["storyboard"] = storyboard
                st.success("Storyboard generated successfully!")
            except Exception as e:
                st.error(f"Failed to generate storyboard: {e}")

if "storyboard" in st.session_state:
    storyboard = st.session_state["storyboard"]

    st.markdown("---")
    st.subheader(f"📌 {storyboard.title}")
    st.info(f"**Aspect Ratio:** {storyboard.aspect_ratio} | **Total Scenes:** {len(storyboard.scenes)}")

    # Display scenes in visually distinct cards
    cols = st.columns(min(len(storyboard.scenes), 3))
    for i, scene in enumerate(storyboard.scenes):
        col = cols[i % len(cols)]
        with col:
            with st.container(border=True):
                st.markdown(f"### Scene {scene.scene_number}")
                st.markdown(f"⏱️ **Duration:** {scene.duration_seconds} seconds")
                st.markdown(f"🎥 **Camera:** {scene.camera_motion}")
                st.markdown(f"💡 **Lighting & Mood:** {scene.lighting_and_mood}")
                st.markdown(f"🖼️ **Visual Prompt:**\n{scene.visual_prompt}")
                st.markdown(f"⚠️ **Negative Prompt:**\n`{scene.negative_prompt}`")

    # Download option and auto-saving to output directory
    json_str = storyboard.model_dump_json(indent=2)

    output_dir = "output"
    filename = get_next_storyboard_filename(output_dir)
    output_path = os.path.join(output_dir, filename)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(json_str)

    st.markdown("---")
    col1, col2 = st.columns([2, 1])
    with col1:
        st.success(f"Automatically saved to local storage: `{output_path}`")
    with col2:
        st.download_button(
            label="📥 Download Storyboard JSON",
            data=json_str,
            file_name=filename,
            mime="application/json",
            type="primary"
        )

    with st.expander("📄 View Raw JSON"):
        st.json(json.loads(json_str))
