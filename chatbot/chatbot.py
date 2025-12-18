import google.generativeai as genai
from rich.console import Console
from rich.markdown import Markdown
import os

# Initialize the console for rich text output
console = Console()

# Configure the Gemini API
GEMINI_API_KEY = "AIzaSyBEKV_s_BTsi3loraxjXI_MwszgpkDmrUU"  # Free API key
genai.configure(api_key=GEMINI_API_KEY)

# Set up the model
model = genai.GenerativeModel('models/gemini-2.0-flash')  # Updated to use Gemini 2.0 Flash
chat = model.start_chat(history=[])

def print_welcome():
    console.print("\n[bold blue]🤖 AI powered Interview Chatbot[/bold blue]")
    console.print("Welcome to your AI interview preparation assistant!")
    console.print("Type your interview questions and get smart responses.")
    console.print("Type 'quit' or 'exit' to end the conversation\n")

def main():
    print_welcome()
    
    while True:
        try:
            # Get user input
            user_input = console.input("[bold green]You:[/bold green] ")
            
            # Check for exit command
            if user_input.lower() in ['quit', 'exit']:
                console.print("\n[bold yellow]Thank you for practicing! Good luck with your interviews! 👋[/bold yellow]")
                break
            
            # Get response from Gemini
            response = chat.send_message(user_input)
            
            # Print the response with markdown formatting
            console.print("\n[bold blue]Interview Assistant:[/bold blue]")
            console.print(Markdown(response.text))
            console.print()  # Add a blank line for readability
            
        except Exception as e:
            console.print(f"\n[bold red]Error:[/bold red] {str(e)}")
            console.print("Please try again or type 'quit' to exit.")

if __name__ == "__main__":
    main() 