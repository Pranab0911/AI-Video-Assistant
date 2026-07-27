"""
Status steps component for showing processing progress in the AI Video Assistant
"""

import streamlit as st
import time

def render_processing_steps():
    """Render the processing steps visualization"""
    if st.session_state.processing_state["stage"] != "processing":
        return

    st.markdown("## 🔄 Processing Video")

    # Create a container for the progress steps
    with st.container(border=True):
        # Progress bar
        progress_value = st.session_state.processing_state["progress"] / 100
        st.progress(progress_value)

        # Status text
        status_text = st.session_state.processing_state["status_text"]
        st.caption(status_text)

        # Steps visualization
        steps = st.session_state.processing_state["steps"]
        current_step = st.session_state.processing_state["current_step"]

        # Create columns for each step
        cols = st.columns(len(steps))

        for i, (col, step) in enumerate(zip(cols, steps)):
            with col:
                if i < current_step:
                    # Completed step
                    st.markdown(f"""
                    <div style="text-align: center; padding: 0.5rem;">
                        <div style="background-color: #10b981; width: 24px; height: 24px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 0.5rem;">
                            ✅
                        </div>
                        <div style="font-size: 0.75rem; color: #10b981; font-weight: 500;">{step}</div>
                    </div>
                    """, unsafe_allow_html=True)
                elif i == current_step:
                    # Current step
                    st.markdown(f"""
                    <div style="text-align: center; padding: 0.5rem;">
                        <div style="background-color: #3b82f6; width: 24px; height: 24px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 0.5rem;">
                            🔄
                        </div>
                        <div style="font-size: 0.75rem; color: #3b82f6; font-weight: 500;">{step}</div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    # Pending step
                    st.markdown(f"""
                    <div style="text-align: center; padding: 0.5rem;">
                        <div style="background-color: #374151; width: 24px; height: 24px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 0.5rem;">
                            ⏳
                        </div>
                        <div style="font-size: 0.75rem; color: #9ca3af;">{step}</div>
                    </div>
                    """, unsafe_allow_html=True)

    # Add a small delay to make the animation visible (in a real app, this would be updated by actual processing)
    # time.sleep(0.1)

def update_processing_step(step_index, status_text):
    """Update the current processing step"""
    st.session_state.processing_state["current_step"] = step_index
    st.session_state.processing_state["status_text"] = status_text
    st.session_state.processing_state["progress"] = int((step_index + 1) /
                                                      st.session_state.processing_state["total_steps"] * 100)

    # In a real app, we would trigger a rerun here to update the UI
    # st.rerun()