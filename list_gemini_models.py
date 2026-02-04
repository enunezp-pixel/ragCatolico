
import google.generativeai as genai
import os

API_KEY = "AIzaSyDbUzMKOBd6u4UXVrbwdYwkewVhMz4bVDc"
genai.configure(api_key=API_KEY)

try:
    print("Listing available models...")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"Error: {e}")
