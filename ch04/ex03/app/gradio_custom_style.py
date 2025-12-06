import gradio as gr
from fastapi import FastAPI

app = FastAPI()

def classify_text(text):
    if "fastapi" in text.lower():
        return "프레임워크 관련 텍스트"
    return "일반 텍스트"

custom_css = """
.gr-button { background-color: #007BFF !important; color: white !important; }
body { background-color: #F0F2F5 !important; }
"""

gradio_app = gr.Interface(
    fn=classify_text,
    inputs="text",
    outputs="text",
    css=custom_css,
    title="FastAPI + Gradio Custom Style"
)

app = gr.mount_gradio_app(app, gradio_app, path="/gradio")
