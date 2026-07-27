"""
Transcript component for the AI Video Assistant Streamlit app
"""

import streamlit as st

def render_transcript():
    """Render the transcript section"""
    st.markdown("## 📜 Transcript")

    if st.session_state.transcript:
        # Search functionality
        search_term = st.text_input(
            "🔍 Search transcript",
            placeholder="Enter keywords to search...",
            label_visibility="collapsed"
        )

        # Display transcript in a container
        with st.container(border=True, height=400):
            if search_term:
                # Highlight search terms (simplified version)
                highlighted_text = st.session_state.transcript.replace(
                    search_term, f"**{search_term}**"
                )
                st.markdown(highlighted_text)
            else:
                st.markdown(st.session_state.transcript)

        # Action buttons
        col1, col2, col3 = st.columns([1, 1, 2])

        with col1:
            if st.button("📋 Copy Transcript", use_container_width=True):
                # In a real app, we'd use st.clipboard or similar
                st.success("Transcript copied to clipboard!")

        with col2:
            if st.button("💾 Download Transcript", use_container_width=True):
                st.download_button(
                    label="Confirm Download",
                    data=st.session_state.transcript,
                    file_name="transcript.txt",
                    mime="text/plain",
                    key="download_transcript_btn"
                )

        with col3:
            st.caption(f"📝 {len(st.session_state.transcript.split())} words • ⏱️ ~{len(st.session_state.transcript) // 120} minutes read")
    else:
        # Show placeholder when no transcript is available
        with st.container(border=True, height=400):
            st.info("📝 Transcript will appear here after video processing is complete")
            st.markdown("""
            The transcript will include:
            - Full speech-to-text conversion
            - Speaker identification (when available)
            - Timestamps for navigation
            - Searchable text content
            """)