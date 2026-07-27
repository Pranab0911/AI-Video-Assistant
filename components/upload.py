"""
Upload component for the AI Video Assistant Streamlit app
"""

import streamlit as st

def render_upload_section():
    """Render the upload section with YouTube URL and file upload options"""
    st.markdown("## 📥 Input Video")

    # Create tabs for different input methods
    tab1, tab2 = st.tabs(["YouTube URL", "Upload File"])

    youtube_url = ""
    uploaded_file = None

    with tab1:
        youtube_url = st.text_input(
            "YouTube URL",
            placeholder="https://www.youtube.com/watch?v=...",
            label_visibility="collapsed"
        )

        # Add a small help text
        st.caption("Supported: YouTube videos (public or unlisted)")

    with tab2:
        uploaded_file = st.file_uploader(
            "Upload a video file",
            type=["mp4", "wav", "mp3", "mkv", "mov"],
            label_visibility="collapsed"
        )

        if uploaded_file is not None:
            st.success(f"✅ File uploaded: {uploaded_file.name}")
            # Show file details
            file_size = len(uploaded_file.getvalue()) / (1024 * 1024)  # MB
            st.caption(f"Size: {file_size:.2f} MB • Type: {uploaded_file.type}")

    return youtube_url, uploaded_file