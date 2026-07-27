# AI Video Assistant - Streamlit Frontend

This is a modern, Streamlit-based frontend for the AI Video Assistant application.

## Features

- Beautiful, modern UI inspired by premium AI applications like ChatGPT and Claude
- Process YouTube videos or upload local files
- Automatic transcription, summarization, and analysis
- Interactive chat with video content using RAG (Retrieval-Augmented Generation)
- Export capabilities (Markdown, JSON, PDF, etc.)
- Analytics dashboard
- Dark/Light theme support
- Session history and management

## How to Run

1. Make sure you have all dependencies installed:
   ```bash
   pip install -r Requirements.txt
   ```

2. Ensure your `.env` file contains the necessary API keys:
   ```
   MISTRAL_API_KEY=your_key_here
   WHISPER_MODEL=small
   SARVAM_API_KEY=your_key_here
   SARVAM_STT_MODEL=saaras:v2.5
   ```

3. Run the Streamlit application:
   ```bash
   streamlit run streamlit_app.py
   ```

4. Open your browser to the URL shown in the terminal (typically http://localhost:8501)

## Project Structure

```
Video Agent/
├── streamlit_app.py          # Main Streamlit application
├── components/               # Reusable UI components
│   ├── __init__.py
│   ├── sidebar.py            # Sidebar with navigation and settings
│   ├── header.py             # Main header with title and search
│   ├── upload.py             # File upload and URL input
│   ├── summary.py            # Video summary display
│   ├── transcript.py         # Transcript viewer with search
│   ├── chat.py               # AI chat interface
│   ├── analytics.py          # Statistics and metrics dashboard
│   └── status_steps.py       # Processing progress indicator
├── core/                     # Backend processing logic (unchanged)
├── utils/                    # Utility functions (unchanged)
├── vector_db/                # Vector storage for RAG
├── Requirements.txt          # Python dependencies
└── .env                      # Environment variables (API keys)
```

## Implementation Notes

This frontend is designed to work seamlessly with the existing backend code in the `core/` and `utils/` directories. It imports and uses the existing functions for:

- Video/audio processing (`utils.audio_processor`)
- Transcription (`core.transcriber`)
- Summarization and title generation (`core.summarize`)
- Information extraction (`core.extractor`)
- RAG chat functionality (`core.ragengine`)
- Vector storage (`core.vector_store`)

The Streamlit app manages state using `st.session_state` and provides a responsive, user-friendly interface for all the video processing capabilities.

## Customization

To modify the appearance or behavior:

1. Edit the CSS in the `load_css()` function in `streamlit_app.py` for styling changes
2. Modify individual component files in the `components/` directory for specific feature changes
3. Update the processing logic in `streamlit_app.py` if you need to change how the backend functions are called

## Troubleshooting

- If you encounter API key errors, check your `.env` file
- For missing dependencies, run `pip install -r Requirements.txt`
- If the app fails to start, check the terminal output for error messages
- For performance issues with large videos, consider adjusting the chunk size in the backend processing