import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def verify_groq_setup():
    api_key = os.environ.get("GROQ_API_KEY")
    
    if not api_key:
        print("❌ GROQ_API_KEY is NOT set in the environment.")
        return False
    
    if api_key == "your_groq_api_key_here":
        print("❌ GROQ_API_KEY is set to the placeholder value 'your_groq_api_key_here'.")
        return False

    print(f"✅ GROQ_API_KEY found: {api_key[:4]}...{api_key[-4:] if len(api_key) > 8 else ''}")
    
    try:
        client = Groq(api_key=api_key)
        # Attempt a very simple API call to verify the key
        models = client.models.list()
        print("✅ Groq API connection successful! Models available.")
        return True
    except Exception as e:
        print(f"❌ Groq API connection failed: {e}")
        return False

if __name__ == "__main__":
    verify_groq_setup()
