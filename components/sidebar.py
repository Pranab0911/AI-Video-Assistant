"""
Sidebar component for the AI Video Assistant Streamlit app
"""

import streamlit as st
from datetime import datetime

def render_sidebar():
    """Render the sidebar with all components"""
    with st.sidebar:
        # App logo and title
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0;">
            <h1 style="font-size: 1.8rem; margin-bottom: 0.5rem;">🎥 AI Video Assistant</h1>
            <p style="color: #94a3b8; font-size: 0.9rem;">Transform videos into insights</p>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        # New Session button
        if st.button("✨ New Session", use_container_width=True, type="primary"):
            # Reset session state
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

        st.divider()

        # Session History
        st.subheader("🕒 Session History")
        if "history" not in st.session_state:
            st.session_state.history = []

        if st.session_state.history:
            for item in reversed(st.session_state.history[-5:]):  # Show last 5
                with st.container():
                    st.caption(f"📹 {item['title']}")
                    st.caption(f"🕒 {item['time']}")
                    st.divider()
        else:
            st.info("No recent sessions")

        st.divider()

        # Recent Videos (placeholder)
        st.subheader("📹 Recent Videos")
        st.info("Recently processed videos will appear here")

        st.divider()

        # Settings expander
        with st.expander("⚙️ Settings", expanded=False):
            # Theme toggle
            theme_mode = st.radio(
                "Theme",
                ["Dark", "Light"],
                index=0 if st.get_option("theme.base") == "dark" else 1,
                horizontal=True
            )

            # Language preference
            language = st.selectbox(
                "Preferred Language",
                ["English", "Spanish", "French", "German", "Hindi"],
                index=0
            )

            # Processing options
            st.checkbox("Enable GPU acceleration", value=False)
            st.checkbox("Save processing history", value=True)

        st.divider()

        # About section
        st.subheader("ℹ️ About")
        st.markdown("""
        **AI Video Assistant** v1.0.0

        A powerful tool for extracting insights from videos using AI.

        Features:
        - Video transcription & summarization
        - Action item extraction
        - Interactive Q&A with video content
        - Export capabilities

        Built with Streamlit & LangChain
        """)

        # Version info
        st.caption("© 2024 AI Video Assistant. All rights reserved.")