import os
from groq import Groq

# Add your Groq API key here
GROQ_API_KEY = "nothing"

def get_groq_client():
    """Get Groq client"""
    return Groq(api_key=GROQ_API_KEY)