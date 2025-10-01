import google.generativeai as genai
from engine.gemini_config import GEMINI_API_KEY

# Test Gemini directly
genai.configure(api_key=GEMINI_API_KEY)

try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = """You are Jarvis, an advanced AI assistant. You help with:
    - Computer control and automation
    - Phone management via ADB
    - File operations and system tasks
    - Code generation and debugging
    - General assistance and information
    
    Be concise, helpful, and accurate in your responses.

User: Check my laptop battery status
Jarvis:"""
    
    response = model.generate_content(prompt)
    print(f"Gemini Response: {response.text}")
    
except Exception as e:
    print(f"Gemini Error: {e}")
    
# Test available models
try:
    models = genai.list_models()
    print("\nAvailable models:")
    for model in models:
        if 'generateContent' in model.supported_generation_methods:
            print(f"- {model.name}")
except Exception as e:
    print(f"Error listing models: {e}")