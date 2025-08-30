from hello import main as hello_main
import os
from dotenv import load_dotenv
from google import genai    
from google.genai import types
import sys


if __name__ == "__main__":
    hello_main()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

list = sys.argv

def setPrompt(list):
    if len(list) < 2:
        print("Error: no prompt provided") 
        sys.exit(1)
    else: 
        return sys.argv[1]

prompt = setPrompt(list)


messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
]

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model='gemini-2.0-flash-001', contents=messages )
print(response.text)
if "--verbose" in sys.argv:
    print(f"User prompt: {sys.argv[1]}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")