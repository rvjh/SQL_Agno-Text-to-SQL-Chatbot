import gradio as gr
from agents import sql_agent


def chat(message, history):

    response = sql_agent.run(message)

    return response.content


demo = gr.ChatInterface(
    fn=chat,
    title="CUstomer Support Agent",
    description="Ask questions about customers and products"
)

if __name__ == "__main__":
    demo.launch(share=True)