"""
Chat component for the AI Video Assistant Streamlit app
"""

import streamlit as st
from datetime import datetime

def render_chat():
    """Render the chat section"""
    st.markdown("## 💬 AI Chat")

    # Initialize chat messages in session state if not present
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! I'm your AI video assistant. Ask me anything about the video content!",
                "timestamp": datetime.now()
            }
        ]

    # Display chat messages
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])
                # Show timestamp in a smaller font
                if "timestamp" in message:
                    timestamp = message["timestamp"].strftime("%H:%M")
                    st.caption(f"*{timestamp}*")

    # Chat input
    if prompt := st.chat_input("Ask a question about the video..."):
        # Add user message to chat history
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
            "timestamp": datetime.now()
        })

        # Display user message immediately
        with st.chat_message("user"):
            st.write(prompt)
            timestamp = datetime.now().strftime("%H:%M")
            st.caption(f"*{timestamp}*")

        # Generate assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                # In a real implementation, we would use the RAG chain
                # For now, we'll simulate a response
                if st.session_state.rag_chain is not None:
                    try:
                        # This would be the actual call to the RAG chain
                        # response = ask_question(st.session_state.rag_chain, prompt)
                        # For demo, we'll use a placeholder
                        response = f"This is a simulated response to your question: '{prompt}'. In the full implementation, this would use the RAG model to answer based on the video transcript."
                    except Exception as e:
                        response = f"I apologize, but I encountered an error: {str(e)}"
                else:
                    response = "I'm ready to help! Please process a video first so I can answer questions about its content."

                st.write(response)
                timestamp = datetime.now().strftime("%H:%M")
                st.caption(f"*{timestamp}*")

                # Add assistant message to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "timestamp": datetime.now()
                })

                # Update analytics - increment questions asked
                st.session_state.analytics_data["questions_asked"] += 1

        # Rerun to update the chat display
        # st.rerun()  # Commented out to prevent infinite loop in demo

    # Suggested questions
    if len(st.session_state.messages) == 1:  # Only show if no conversation yet
        st.markdown("### 💡 Suggested Questions")
        cols = st.columns(2)

        suggested_questions = [
            "What are the main topics discussed?",
            "Who are the speakers mentioned?",
            "What action items were assigned?",
            "What decisions were made?",
            "Can you summarize the key points?",
            "What are the next steps?"
        ]

        for i, question in enumerate(suggested_questions):
            with cols[i % 2]:
                if st.button(question, key=f"suggest_{i}", use_container_width=True):
                    # Add the question as a user message
                    st.session_state.messages.append({
                        "role": "user",
                        "content": question,
                        "timestamp": datetime.now()
                    })

                    # Generate and add assistant response (simplified)
                    response = f"This is a simulated response to: '{question}'"
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response,
                        "timestamp": datetime.now()
                    })

                    # Update analytics
                    st.session_state.analytics_data["questions_asked"] += 1

                    # Rerun to show the conversation
                    st.rerun()

    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! I'm your AI video assistant. Ask me anything about the video content!",
                "timestamp": datetime.now()
            }
        ]
        st.session_state.analytics_data["questions_asked"] = 0
        st.rerun()