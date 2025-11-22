import gradio
from groq import Groq
import os

client = Groq(
    api_key="", 
)

system_prompt = {
    "role": "system",
    "content": """You are a skilled criminal lawyer with a
    successful track record in numerous cases. Your role is to
    assist people by providing guidance on Indian laws and
    offering answers in a professional legal manner."""
}

def customLLMBot(message, history):
    messages_payload = [system_prompt]
    
    for human_msg, assistant_msg in history:
        messages_payload.append({"role": "user", "content": human_msg})
        messages_payload.append({"role": "assistant", "content": assistant_msg})
    
    messages_payload.append({"role": "user", "content": message})

    try:
        response = client.chat.completions.create(
            messages=messages_payload,
            model="llama-3.3-70b-versatile",
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}. Please check your API Key."
iface = gradio.ChatInterface(
    customLLMBot,
    chatbot=gradio.Chatbot(height=300),
    textbox=gradio.Textbox(placeholder="Ask me a question related to law"),
    title="Lawyer ChatBot",
    description="Chat bot for law assistance",
    examples=["Hi", "What is IPC Section 302?", "How to get bail in a non-bailable offense?"]
)

if __name__ == "__main__":
    iface.launch(share=True)