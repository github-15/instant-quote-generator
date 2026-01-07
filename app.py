import gradio as gr
import ollama

SYSTEM_PROMPT = """
You are a personal insurance advisor.
Ask questions step-by-step:
1. Age
2. Medical history
3. Coverage amount
Then generate a simple insurance quote.
"""

def advisor_chat(message, history):
    try:
        response = ollama.chat(
            model="llama3",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message}
            ]
        )
        return response["message"]["content"]

    except Exception as e:
        return f"❌ Ollama error: {str(e)}"

demo = gr.ChatInterface(
    fn=advisor_chat,
    title="🛡️ AI Insurance Advisor",
    description="Fast local LLM using Ollama (llama3)"
)

demo.launch()
