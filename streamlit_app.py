"""
AI Video Assistant - Streamlit Frontend
A beautiful, modern frontend for the AI Video Assistant built with Streamlit.
"""

import streamlit as st
import os
import sys
import time
from pathlib import Path
from datetime import datetime
import time
from dotenv import load_dotenv

# Add the parent directory to sys.path to import modules
sys.path.append(str(Path(__file__).parent))

# Import components
from components.sidebar import render_sidebar
from components.header import render_header
from components.upload import render_upload_section
from components.summary import render_summary
from components.transcript import render_transcript
from components.chat import render_chat
from components.analytics import render_analytics
from components.status_steps import render_processing_steps

# Import backend modules
from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarize import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
from core.ragengine import build_rag_chain,ask_question
from core.vector_store import get_retriever, build_vector_store, load_vector_store

load_dotenv()
# Page configuration
st.set_page_config(
    page_title="AI Video Assistant",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state
def initialize_session_state():
    """Initialize session state variables"""
    if "processing_state" not in st.session_state:
        st.session_state.processing_state = {
            "stage": "idle",  # idle, processing, completed, error
            "current_step": 0,
            "total_steps": 9,
            "steps": [
                "Downloading",
                "Extracting Audio",
                "Speech Recognition",
                "Chunking",
                "Embedding",
                "Vector Database",
                "Generating Summary",
                "Generating Action Items",
                "Ready"
            ],
            "progress": 0,
            "status_text": "",
            "error": None
        }

    if "video_processed" not in st.session_state:
        st.session_state.video_processed = False

    if "transcript" not in st.session_state:
        st.session_state.transcript = ""

    if "summary" not in st.session_state:
        st.session_state.summary = ""

    if "title" not in st.session_state:
        st.session_state.title = ""

    if "action_items" not in st.session_state:
        st.session_state.action_items = ""

    if "key_decisions" not in st.session_state:
        st.session_state.key_decisions = ""

    if "open_questions" not in st.session_state:
        st.session_state.open_questions = ""

    if "rag_chain" not in st.session_state:
        st.session_state.rag_chain = None

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! I'm your AI Video Assistant. Process a video to start chatting about its content.",
                "timestamp": datetime.now()
            }
        ]

    if "analytics_data" not in st.session_state:
        st.session_state.analytics_data = {
            "video_duration": 0,
            "processing_time": 0,
            "language": "english",
            "word_count": 0,
            "token_count": 0,
            "chunk_count": 0,
            "embedding_count": 0,
            "questions_asked": 0
        }

    if "history" not in st.session_state:
        st.session_state.history = []

# Custom CSS for modern, premium look
def load_css():
    st.markdown("""
    <style>
    /* Import Google fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Base styles */
    .stApp {
        font-family: 'Inter', sans-serif;
        background-color: #0e1117;
        color: #fafafa;
    }

    /* Main container */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #1a1d24;
        border-right: 1px solid #30363d;
    }

    [data-testid="stSidebar"] .stButton>button {
        width: 100%;
        margin-bottom: 0.5rem;
    }

    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: #fafafa;
        font-weight: 600;
    }

    /* Cards and containers */
    .stContainer > div {
        background-color: #1a1d24;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border: 1px solid #30363d;
        margin-bottom: 1.5rem;
    }

    /* Buttons */
    .stButton>button {
        background-color: #2563eb;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 500;
        transition: all 0.2s ease;
        border: 1px solid #2563eb;
    }

    .stButton>button:hover {
        background-color: #1d4ed8;
        transform: translateY(-1px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        border-color: #1d4ed8;
    }

    .stButton>button:active {
        transform: translateY(0);
    }

    /* Primary button */
    .stButton>button[kind="primary"] {
        background-color: #10b981;
        border-color: #10b981;
    }

    .stButton>button[kind="primary"]:hover {
        background-color: #059669;
        border-color: #059669;
    }

    /* Text inputs */
    .stTextInput>div>div>input {
        background-color: #2d3748;
        border: 1px solid #4a5568;
        border-radius: 8px;
        color: #fafafa;
        padding: 0.75rem 1rem;
    }

    .stTextInput>div>div>input:focus {
        border-color: #2563eb;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.2);
    }

    /* File uploader */
    .stFileUploader>div {
        border: 2px dashed #4a5568;
        border-radius: 12px;
        padding: 2rem;
        text-align: center;
        background-color: #1a202c;
        transition: all 0.2s ease;
    }

    .stFileUploader>div:hover {
        border-color: #2563eb;
        background-color: #2d3748;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }

    .stTabs [data-baseweb="tab"] {
        background-color: #1a202c;
        border-radius: 8px 8px 0 0;
        padding: 0.75rem 1.5rem;
        border: none;
        border-bottom: 2px solid transparent;
        transition: all 0.2s ease;
    }

    .stTabs [aria-selected="true"] {
        background-color: #2563eb;
        color: white;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background-color: #1a202c;
        border: 1px solid #2d3748;
        padding: 1rem;
        border-radius: 8px;
    }

    /* Success/error messages */
    .stSuccess {
        background-color: #065f46;
        border: 1px solid #064e3b;
        color: #a7f3d0;
    }

    .stError {
        background-color: #7f1d1d;
        border: 1px solid #7f1d1d;
        color: #fca5a5;
    }

    .stInfo {
        background-color: #1e3a8a;
        border: 1px solid #1e40af;
        color: #bfdbfe;
    }

    /* Progress bar */
    .stProgress>div>div>div>div {
        background-color: #10b981;
    }

    /* Chat messages */
    [data-testid="stChatMessage"] {
        background-color: #1a202c;
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
    }

    [data-testid="stChatMessage"][data-author="user"] {
        background-color: #2563eb;
        margin-left: 20%;
    }

    [data-testid="stChatMessage"][data-author="assistant"] {
        background-color: #374151;
        margin-right: 20%;
    }

    /* Expander */
    .streamlit-expanderHeader {
        background-color: #1a202c;
        border-radius: 8px;
    }

    /* Download button */
    .stDownloadButton>button {
        background-color: #6b7280;
        border: 1px solid #6b7280;
    }

    .stDownloadButton>button:hover {
        background-color: #4b5563;
        border-color: #4b5563;
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Custom classes for specific components */
    .processing-step {
        text-align: center;
        padding: 0.5rem;
    }

    .processing-step-icon {
        width: 24px;
        height: 24px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 0.5rem;
        font-size: 1.2rem;
    }

    .processing-step-title {
        font-size: 0.75rem;
        font-weight: 500;
        margin-bottom: 0.25rem;
    }

    .processing-step-status {
        font-size: 0.7rem;
        color: #9ca3af;
    }

    .status-complete {
        background-color: #10b981;
        color: white;
    }

    .status-current {
        background-color: #3b82f6;
        color: white;
    }

    .status-pending {
        background-color: #374151;
        color: #d1d5db;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    """Main application function"""
    # Load custom CSS
    load_css()

    # Initialize session state
    initialize_session_state()

    # Render sidebar
    render_sidebar()

    # Main content area
    # Header
    render_header()

    # Main content columns
    col1, col2 = st.columns([3, 1])

    with col1:
        # Upload section
        youtube_url, uploaded_file = render_upload_section()

        # Process button
        process_disabled = st.session_state.processing_state["stage"] == "processing"
        if st.button("Process Video", type="primary", use_container_width=True, disabled=process_disabled):
            if youtube_url:
                process_youtube_url(youtube_url)
            elif uploaded_file:
                process_uploaded_file(uploaded_file)
            else:
                show_error("Please provide a YouTube URL or upload a file")

        # Show processing steps if processing
        if st.session_state.processing_state["stage"] == "processing":
            st.markdown("### ⚙️ Processing Steps")
            render_processing_steps()

        # Show results if processed
        if st.session_state.video_processed and st.session_state.processing_state["stage"] == "completed":
            st.success("✅ Video processed successfully!")

            # Add to history
            if st.session_state.title:
                history_item = {
                    "title": st.session_state.title,
                    "time": datetime.now().strftime("%b %d, %H:%M"),
                    "timestamp": datetime.now()
                }
                # Avoid duplicates
                if not any(item["title"] == history_item["title"] for item in st.session_state.get("history", [])):
                    st.session_state.history.append(history_item)
                    # Keep only last 10 items
                    if len(st.session_state.history) > 10:
                        st.session_state.history = st.session_state.history[-10:]

            # Results tabs
            tab1, tab2, tab3, tab4 = st.tabs(["📋 Summary", "✅ Action Items", "📜 Transcript", "💬 AI Chat"])

            with tab1:
                render_summary()

            with tab2:
                # Action items placeholder
                st.info("Action items section coming soon")
                # In a real implementation, we would render the action items here

            with tab3:
                render_transcript()

            with tab4:
                render_chat()

    with col2:
        # Right panel - Analytics
        render_analytics()

    # Bottom section - Download buttons
    if st.session_state.video_processed and st.session_state.processing_state["stage"] == "completed":
        st.divider()
        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            if st.button("📥 Download Summary", use_container_width=True):
                download_summary()

        with col2:
            if st.button("📥 Download Transcript", use_container_width=True):
                download_transcript()

        with col3:
            if st.button("📄 Export Markdown", use_container_width=True):
                export_markdown()

        with col4:
            if st.button("📄 Export PDF", use_container_width=True):
                export_pdf()

        with col5:
            if st.button("📊 Export JSON", use_container_width=True):
                export_json()

def process_youtube_url(url):
    """Process a YouTube URL"""
    try:
        # Reset processing state
        st.session_state.processing_state = {
            "stage": "processing",
            "current_step": 0,
            "total_steps": 9,
            "steps": [
                "Downloading",
                "Extracting Audio",
                "Speech Recognition",
                "Chunking",
                "Embedding",
                "Vector Database",
                "Generating Summary",
                "Generating Action Items",
                "Ready"
            ],
            "progress": 0,
            "status_text": "Starting processing...",
            "error": None
        }

        # Process the video step by step with UI updates
        # Step 1: Download
        update_processing_step(0, "Downloading audio from YouTube...")
        time.sleep(0.5)  # Simulate processing time
        chunks = process_input(url)

        # Step 2: Extract audio (already done in process_input)
        update_processing_step(1, "Audio extracted successfully")
        time.sleep(0.5)

        # Step 3: Speech recognition
        update_processing_step(2, "Transcribing audio...")
        time.sleep(2)  # Simulate processing time
        transcript = transcribe_all(chunks, language="english")
        st.session_state.transcript = transcript

        # Step 4: Chunking (already done)
        update_processing_step(3, "Text chunked for processing")
        time.sleep(0.5)

        # Step 5: Embedding
        update_processing_step(4, "Creating embeddings...")
        time.sleep(1)
        vector_store = build_vector_store(transcript)

        # Step 6: Vector database
        update_processing_step(5, "Vector store created")
        time.sleep(0.5)
        retriever = get_retriever(vector_store, k=4)

        # Step 7: Generate summary
        update_processing_step(6, "Generating summary...")
        time.sleep(1.5)
        summary = summarize(transcript)
        title = generate_title(transcript)
        st.session_state.summary = summary
        st.session_state.title = title

        # Step 8: Generate action items and decisions
        update_processing_step(7, "Extracting action items and decisions...")
        time.sleep(1)
        action_items = extract_action_items(transcript)
        key_decisions = extract_key_decisions(transcript)
        open_questions = extract_questions(transcript)
        st.session_state.action_items = action_items
        st.session_state.key_decisions = key_decisions
        st.session_state.open_questions = open_questions

        # Step 9: Build RAG chain
        update_processing_step(8, "Building RAG chain for chat...")
        time.sleep(1)
        rag_chain = build_rag_chain(transcript)
        st.session_state.rag_chain = rag_chain

        # Update analytics (using actual data where possible)
        word_count = len(transcript.split())
        update_analytics(
            video_duration=120,  # Placeholder - would need to get from audio processing
            processing_time=30,  # Placeholder - actual processing time
            word_count=word_count,
            token_count=int(word_count * 1.3),  # Rough estimate
            chunk_count=len(chunks),
            embedding_count=len(chunks)  # Assuming one embedding per chunk
        )

        # Mark as complete
        st.session_state.processing_state["stage"] = "completed"
        st.session_state.video_processed = True
        st.session_state.processing_state["progress"] = 100
        st.session_state.processing_state["status_text"] = "Processing complete!"

        # Force a rerun to update the UI
        time.sleep(0.5)
        st.rerun()

    except Exception as e:
        st.session_state.processing_state["stage"] = "error"
        st.session_state.processing_state["error"] = str(e)
        show_error(f"Processing failed: {str(e)}")
        # Rerun to show error state
        time.sleep(0.5)
        st.rerun()

def process_uploaded_file(uploaded_file):
    """Process an uploaded file"""
    try:
        # Save uploaded file temporarily
        temp_path = f"temp_{uploaded_file.name}"
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        # Process the file (using the same function as YouTube for simplicity)
        process_youtube_url(temp_path)

        # Clean up
        if os.path.exists(temp_path):
            os.remove(temp_path)

    except Exception as e:
        st.session_state.processing_state["stage"] = "error"
        st.session_state.processing_state["error"] = str(e)
        show_error(f"Processing failed: {str(e)}")
        # Rerun to show error state
        time.sleep(0.5)
        st.rerun()

def update_processing_step(step_index, status_text):
    """Update the current processing step"""
    st.session_state.processing_state["current_step"] = step_index
    st.session_state.processing_state["status_text"] = status_text
    st.session_state.processing_state["progress"] = int((step_index + 1) /
                                                      st.session_state.processing_state["total_steps"] * 100)

def update_analytics(video_duration=0, processing_time=0, language="english",
                    word_count=0, token_count=0, chunk_count=0, embedding_count=0):
    """Update analytics data"""
    st.session_state.analytics_data.update({
        "video_duration": video_duration,
        "processing_time": processing_time,
        "language": language,
        "word_count": word_count,
        "token_count": token_count,
        "chunk_count": chunk_count,
        "embedding_count": embedding_count
    })

def show_error(message):
    """Show an error message"""
    st.error(message)

def download_summary():
    """Download summary as text file"""
    if st.session_state.summary:
        st.download_button(
            label="Download Summary",
            data=st.session_state.summary,
            file_name="summary.txt",
            mime="text/plain",
            key="download_summary"
        )

def download_transcript():
    """Download transcript as text file"""
    if st.session_state.transcript:
        st.download_button(
            label="Download Transcript",
            data=st.session_state.transcript,
            file_name="transcript.txt",
            mime="text/plain",
            key="download_transcript"
        )

def export_markdown():
    """Export as markdown"""
    markdown_content = f"""# {st.session_state.title}

## Summary
{st.session_state.summary}

## Action Items
{st.session_state.action_items}

## Key Decisions
{st.session_state.key_decisions}

## Open Questions
{st.session_state.open_questions}

## Transcript
{st.session_state.transcript}
"""
    st.download_button(
        label="Download Markdown",
        data=markdown_content,
        file_name="video_summary.md",
        mime="text/markdown",
        key="download_markdown"
    )

def export_pdf():
    """Export as PDF (placeholder)"""
    st.info("PDF export functionality coming soon!")

def export_json():
    """Export all data as JSON"""
    import json
    from datetime import datetime

    data = {
        "title": st.session_state.title,
        "summary": st.session_state.summary,
        "action_items": st.session_state.action_items,
        "key_decisions": st.session_state.key_decisions,
        "open_questions": st.session_state.open_questions,
        "transcript": st.session_state.transcript,
        "analytics": st.session_state.analytics_data,
        "timestamp": datetime.now().isoformat()
    }

    st.download_button(
        label="Download JSON",
        data=json.dumps(data, indent=2),
        file_name="video_analysis.json",
        mime="application/json",
        key="download_json"
    )

if __name__ == "__main__":
    main()