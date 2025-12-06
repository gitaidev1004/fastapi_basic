import gradio as gr
from fastapi import FastAPI
import requests

app = FastAPI()
API_URL = "http://localhost:8000/predict"

def get_prediction(text):
    response = requests.post(API_URL, json={"text": text})
    return response.json().get("result", "No response")

with gr.Blocks() as demo:
    inp = gr.Textbox(label="Text Input")
    out = gr.Textbox(label="Prediction")
    inp.change(get_prediction, inputs=inp, outputs=out)

app = gr.mount_gradio_app(app, demo, path="/gradio_predict")
