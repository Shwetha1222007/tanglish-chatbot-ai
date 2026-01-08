from transformers import pipeline
import gradio as gr

# Load model
chatbot = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

def tanglish_bot(user_input, history):
    prompt = f"""
You are a friendly chatbot.
Reply ONLY in Tanglish (Tamil words written in English + simple English).
Use words like machi, seri, romba, konjam.

User: {user_input}
Bot:
"""
    response = chatbot(prompt, max_length=100)
    bot_reply = response[0]["generated_text"]

    history.append((user_input, bot_reply))
    return history, ""

with gr.Blocks() as app:
    gr.Markdown("## 🤖 Tanglish Chatbot 😄")
    gr.Markdown("Type in Tamil + English mix (Tanglish)")

    chat_ui = gr.Chatbot()
    msg = gr.Textbox(placeholder="Example: innaiku romba tired-aa iruku")
    clear = gr.Button("Clear")

    msg.submit(tanglish_bot, [msg, chat_ui], [chat_ui, msg])
    clear.click(lambda: None, None, chat_ui, queue=False)

app.launch()
