import google.generativeai as genai

# Configure the Gemini API
GEMINI_API_KEY = "AIzaSyBEKV_s_BTsi3loraxjXI_MwszgpkDmrUU"
genai.configure(api_key=GEMINI_API_KEY)

# List available models
for m in genai.list_models():
    print(f"Model: {m.name}")
    print(f"Display name: {m.display_name}")
    print(f"Description: {m.description}")
    print(f"Generation methods: {m.supported_generation_methods}")
    print("---") 