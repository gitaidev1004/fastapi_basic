from fastapi import FastAPI
import gradio as gr

app = FastAPI(title="FastAPI + Gradio Integration")

def greet(name):
    return f"안녕하세요, {name}님! FastAPI와 Gradio가 함께 작동 중입니다."

gradio_interface = gr.Interface(fn=greet, inputs="text", outputs="text")
app = gr.mount_gradio_app(app, gradio_interface, path="/gradio")

@app.get("/")
async def root():
    return {"message": "메인 FastAPI 엔드포인트입니다."}
