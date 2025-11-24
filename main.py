from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the OpenAI API key from environment variables
openai_api_key = os.getenv("OPENAI_API_KEY")

# Check if the API key is available
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Configure the OpenAI Client
try:
    openai_client = OpenAI(api_key=openai_api_key)
    print("OpenAI client successfully configured.")
except Exception as e:
    print(f"Error configuring OpenAI client: {e}")
    exit()

def get_ai_response(message):
    """
    Sends a message to the OpenAI API and gets a response.
    """
    try:
        print(f"Sending message to OpenAI: '{message}'")
        response = openai_client.chat.completions.create(
            model="gpt-5.1",
            messages=[{"role": "user", "content": message}]
        )
        ai_reply_content = response.choices[0].message.content
        return ai_reply_content
    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == "__main__":
    my_message = "Write a Poem to my mom Laila congratulating her for her 74th birthday!"
    ai_reply = get_ai_response(my_message)
    
    print("\n🤖 AI's Reply: \n")
    print(f"{ai_reply}")
