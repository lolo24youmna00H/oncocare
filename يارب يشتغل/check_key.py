import os
from openai import OpenAI
from dotenv import load_dotenv

# Use basic prints to avoid Unicode errors in this terminal
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

print("-" * 30)
if not api_key:
    print("STATUS: FAILED")
    print("REASON: No API key found in your .env file.")
else:
    api_key = api_key.strip()
    length = len(api_key)
    has_dots = "..." in api_key
    
    print(f"Key Found: YES")
    print(f"Key Length: {length} chars")
    
    if has_dots:
        print("STATUS: FAILED")
        print("REASON: Your key has '...' in it. This means it was CUT OFF when you copied it.")
        print("ACTION: Please go back to OpenAI and copy the FULL key without any dots.")
    elif length < 30:
        print("STATUS: FAILED")
        print("REASON: The key is too short. It should be much longer.")
    else:
        print("STATUS: Testing with OpenAI server...")
        try:
            client = OpenAI(api_key=api_key)
            client.models.list()
            print("STATUS: SUCCESS")
            print("RESULT: Your key is 100% working!")
        except Exception as e:
            print("STATUS: FAILED")
            print(f"API ERROR: {str(e)}")
print("-" * 30)
