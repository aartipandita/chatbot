# AI powered Interview Chatbot

An intelligent chatbot designed to help with interview preparation, powered by Google's Gemini AI.

## Setup

1. Make sure you have Python 3.7+ installed
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command Line Interface
Run the command-line interview chatbot:
```bash
python chatbot.py
```
- Type your interview questions and press Enter to get responses
- Type 'quit' or 'exit' to end the conversation

### Web Interface
Run the web interface:
```bash
streamlit run web_chatbot.py
```
- Open your browser at the provided URL (usually http://localhost:8501)
- Type your interview questions in the chat input at the bottom
- Use the sidebar to clear chat history
- The interface is responsive and works on both desktop and mobile

## Features

### Command Line Version
- Interactive command-line interface
- Rich text formatting for better readability
- Markdown support in responses
- Conversation history maintained during the session
- Interview-focused responses

### Web Interface Version
- Modern, user-friendly web interface
- Real-time interview simulation
- Smart responses for interview questions
- Persistent chat history during the session
- Markdown support
- Responsive design
- Clear chat functionality
- Sidebar with information

## Security Note

The API key is currently hardcoded in the scripts for demonstration purposes. In a production environment, you should:
1. Store the API key in environment variables
2. Use a .env file (not tracked in version control)
3. Implement proper API key rotation and security measures 