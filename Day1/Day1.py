import os

from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
response = client.responses.create(
    model="gemini-2.5-flash",
    contents= "explain to me how does a gemini API work in one sentences"
)
print(response.text)