from fastapi import FastAPI
from pydantic import BaseModel
import openai  # Correctly import the openai module

app = FastAPI()


import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")
class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(request: ChatRequest):
    fallback_reply = (
        "This is an AI chatbot built using FastAPI and Streamlit. "
        "It uses Large Language Models to answer user queries."
    )

    try:
      #  response = openai.ChatCompletion.create(  # Use the correct method
       #     model="gpt-3.5-turbo",
        #    messages=[
         #       {"role": "system", "content": "You are a helpful AI assistant."},
          #      {"role": "user", "content": request.message}
           # ]
      #  )
        return {"reply": response['choices'][0]['message']['content']}  # Access response correctly
    except Exception as e:
        print("Error:", e)
        return {"reply": fallback_reply}