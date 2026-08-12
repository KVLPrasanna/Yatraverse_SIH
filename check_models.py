# import os
# from dotenv import load_dotenv
# from google import genai
#
# load_dotenv()
#
# client = genai.Client(
#     api_key=os.getenv("GEMINI_API_KEY")
# )
#
# print("Available Models:\n")
#
# for model in client.models.list():
#     print(model.name)

import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")

print("API key loaded:", bool(api_key))


if not api_key:
    print("ERROR: GEMINI_API_KEY was not found.")
    exit()


client = genai.Client(
    api_key=api_key
)


print("\nTesting Gemini API...")
print("Model: gemini-2.0-flash\n")


try:

    response = client.models.generate_content(

        model="gemini-2.0-flash",

        contents="Say hello to YatraVerse AI in one short sentence."

    )

    print("SUCCESS!")
    print("\nGemini Response:")
    print(response.text)


except Exception as e:

    print("\nGEMINI ERROR:")
    print(type(e).__name__)
    print(e)