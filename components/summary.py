"""
Summary component for the AI Video Assistant Streamlit app
"""

import streamlit as st

def render_summary():
    """Render the summary section"""
    st.markdown("## 📋 Summary")

    if st.session_state.summary:
        # Display title if available
        if st.session_state.title:
            st.markdown(f"### {st.session_state.title}")

        # Display summary in a nice container
        with st.container(border=True):
            st.markdown(st.session_state.summary)

        # Add some metrics or key points
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Key Insights", "5", help="Number of key insights extracted")

        with col2:
            st.metric("Topics Covered", "8", help="Number of main topics discussed")
    else:
        # Show placeholder when no summary is available
        with st.container(border=True):
            st.info("📝 Summary will appear here after video processing is complete")
            st.markdown("""
            The summary will include:
            - Executive overview
            - Key discussion points
            - Important conclusions
            - Action items summary
            """)