import gradio as gr
from fastapi import FastAPI

app = FastAPI()

def sentiment_analysis(text):
    return "긍정" if "좋다" in text else "부정"

with gr.Blocks() as demo:
    with gr.Tabs():
        with gr.TabItem("Sentiment"):
            txt_input = gr.Textbox(label="문장 입력")
            txt_output = gr.Label()
            txt_input.change(sentiment_analysis, inputs=txt_input, outputs=txt_output)
        with gr.TabItem("Echo"):
            echo_input = gr.Textbox(label="Echo Input")
            echo_output = gr.Textbox()
            echo_input.change(lambda x: x, inputs=echo_input, outputs=echo_output)

app = gr.mount_gradio_app(app, demo, path="/gradio_tabs")
