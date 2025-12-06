import gradio as gr

def greet(name):
    return f"안녕하세요, {name}님!"

with gr.Blocks() as demo:
    gr.Markdown("# Gradio 템플릿 예제")
    name_input = gr.Textbox(label="이름을 입력하세요")
    greet_btn = gr.Button("인사")
    output = gr.Textbox(label="결과")
    greet_btn.click(fn=greet, inputs=name_input, outputs=output)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, debug=True)
