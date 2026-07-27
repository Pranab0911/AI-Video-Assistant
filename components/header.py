"""
Header component for the AI Video Assistant Streamlit app
"""

import streamlit as st

def render_header():
    """Render the header with title, subtitle, search, and settings"""
    # Main title and subtitle
    st.markdown("""
    <div style="padding: 1rem 0; border-bottom: 1px solid #334155; margin-bottom: 2rem;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
            <div>
                <h1 style="font-size: 2.2rem; margin: 0; background: linear-gradient(to right, #60a5fa, #a78bfa); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">AI Video Assistant</h1>
                <p style="color: #94a3b8; font-size: 1.1rem; margin-top: 0.5rem;">Transform Any Video Into Actionable Knowledge</p>
            </div>
            <div style="display: flex; align-items: center; gap: 1rem;">
                <div style="position: relative;">
                    <input type="text" placeholder="Search videos..." style="padding: 0.5rem 1rem; border: 1px solid #4a5568; border-radius: 8px; background-color: #2d3748; color: white; min-width: 200px;">
                    <span style="position: absolute; right: 10px; top: 50%; transform: translateY(-50%); color: #64748b;">🔍</span>
                </div>
                <button style="background: transparent; border: none; color: #94a3b8; font-size: 1.5rem; cursor: pointer;">⚙️</button>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)