import gradio as gr

def predict_text(text):
    score = len(text)
    label = 'positive' if any(k in text.lower() for k in ['좋','good','well']) else 'negative'
    return label, score

iface = gr.Interface(fn=predict_text, inputs=gr.Textbox(lines=2, placeholder='문장 입력'), outputs=[gr.Textbox(label='Label'), gr.Number(label='Score')])

if __name__ == '__main__':
    iface.launch()
