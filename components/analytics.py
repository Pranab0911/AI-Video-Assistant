"""
Analytics component for the AI Video Assistant Streamlit app
"""

import streamlit as st

def render_analytics():
    """Render the analytics section"""
    st.markdown("## 📊 Analytics")

    if st.session_state.video_processed:
        # Display metrics in a grid
        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                label="Video Duration",
                value=f"{int(st.session_state.analytics_data['video_duration'] // 60)}:{int(st.session_state.analytics_data['video_duration'] % 60):02d}" if st.session_state.analytics_data['video_duration'] > 0 else "N/A"
            )

            st.metric(
                label="Language Detected",
                value=st.session_state.analytics_data['language'].title()
            )

            st.metric(
                label="Word Count",
                value=f"{st.session_state.analytics_data['word_count']:,}"
            )

            st.metric(
                label="Token Count",
                value=f"{st.session_state.analytics_data['token_count']:,}"
            )

        with col2:
            st.metric(
                label="Processing Time",
                value=f"{int(st.session_state.analytics_data['processing_time'] // 60)}:{int(st.session_state.analytics_data['processing_time'] % 60):02d}" if st.session_state.analytics_data['processing_time'] > 0 else "N/A"
            )

            st.metric(
                label="Text Chunks",
                value=f"{st.session_state.analytics_data['chunk_count']:,}"
            )

            st.metric(
                label="Embeddings Created",
                value=f"{st.session_state.analytics_data['embedding_count']:,}"
            )

            st.metric(
                label="Questions Asked",
                value=f"{len(st.session_state.get('messages', [])) // 2:,}"  # Approximate: half are user questions
            )
    else:
        # Show placeholder when no video is processed
        st.info("📊 Analytics will appear here after video processing is complete")

        # Show empty metric cards
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Video Duration", "00:00")
            st.metric("Language Detected", "N/A")
            st.metric("Word Count", "0")
            st.metric("Token Count", "0")

        with col2:
            st.metric("Processing Time", "00:00")
            st.metric("Text Chunks", "0")
            st.metric("Embeddings Created", "0")
            st.metric("Questions Asked", "0")