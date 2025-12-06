import gradio as gr
from .app_model import preprocess_text, postprocess_result

def predict(text):
    return postprocess_result(preprocess_text(text))

with gr.Blocks() as demo:
    gr.Markdown('# Gradio Blocks - Demo')
    with gr.Row():
        txt = gr.Textbox(label='Input text')
        out = gr.Textbox(label='Result')
    txt.submit(predict, inputs=txt, outputs=out)

if __name__ == '__main__':
    demo.launch()
