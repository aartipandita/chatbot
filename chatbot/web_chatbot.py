import streamlit as st
import google.generativeai as genai
from datetime import datetime

# Configure the Gemini API
GEMINI_API_KEY = "AIzaSyBEKV_s_BTsi3loraxjXI_MwszgpkDmrUU"  # Free API key
genai.configure(api_key=GEMINI_API_KEY)

# Set up the model - using Gemini 2.0 Flash
model = genai.GenerativeModel('models/gemini-2.0-flash')  # Updated to use Gemini 2.0 Flash

# Initialize session state for chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def initialize_chat():
    if "chat" not in st.session_state:
        st.session_state.chat = model.start_chat(history=[])

def main():
    st.set_page_config(
        page_title="AI powered Interview Chatbot",
        page_icon="🤖",
        layout="centered"
    )
    
    st.title("🤖 AI powered Interview Chatbot")
    
    # Initialize chat
    initialize_chat()
    
    # Display chat history
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type your interview question here..."):
        # Add user message to chat history
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get and display assistant response
        with st.chat_message("assistant"):
            try:
                response = st.session_state.chat.send_message(prompt)
                st.markdown(response.text)
                # Add assistant response to chat history
                st.session_state.chat_history.append({"role": "assistant", "content": response.text})
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    # Add a sidebar with information
    with st.sidebar:
        st.header("About")
        st.markdown("""
        This is an AI powered Interview Chatbot designed to help with interview preparation.
        
        Features:
        - Real-time interview simulation
        - Smart responses for interview questions
        - Markdown support
        - Chat history
        - Responsive design
        """)
        
        # Add a clear chat button
        if st.button("Clear Chat"):
            st.session_state.chat_history = []
            st.session_state.chat = model.start_chat(history=[])
            st.rerun()

if __name__ == "__main__":
    main() 