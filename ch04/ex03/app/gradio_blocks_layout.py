import gradio as gr
from fastapi import FastAPI

app = FastAPI()

def greet(name):
    return f"Hello {name}!"

def classify(text):
    return f"Length: {len(text)}"

with gr.Blocks() as demo:
    with gr.Row():
        name_input = gr.Textbox(label="Name")
        greet_output = gr.Textbox(label="Greeting")
    with gr.Row():
        text_input = gr.Textbox(label="Text")
        classify_output = gr.Textbox(label="Text Info")
    name_input.change(greet, inputs=name_input, outputs=greet_output)
    text_input.change(classify, inputs=text_input, outputs=classify_output)

app = gr.mount_gradio_app(app, demo, path="/gradio_blocks")
