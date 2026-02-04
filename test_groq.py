#!/usr/bin/env python3
"""
Simplified test inside Docker container to check Groq API
"""
import os
import sys

print("Testing Groq API from Docker container...")

groq_key = os.environ.get("GROQ_API_KEY")
if not groq_key:
    print("ERROR: GROQ_API_KEY not found in environment!")
    sys.exit(1)

print(f"API Key found (first 20 chars): {groq_key[:20]}...")

try:
    from groq import Groq
    print("Groq library imported successfully")
    
    client = Groq(api_key=groq_key)
    print("Groq client created")
    
    print("Sending test request...")
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": "Responde solo 'OK'"}],
        model="llama-3.3-70b-versatile",
        temperature=0.0,
        max_tokens=5
    )
    
    answer = response.choices[0].message.content
    print(f"SUCCESS! Groq responded: {answer}")
    
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
