import gradio as gr
import time

def greet(name):
    time.sleep(1)
    return f"반갑습니다, {name}님!"

with gr.Blocks() as demo:
    gr.Markdown("### Gradio 이벤트 및 콜백 예제")
    name = gr.Textbox(label="이름 입력", placeholder="홍길동")
    output = gr.Textbox(label="인사 결과")
    greet_btn = gr.Button("인사하기")
    greet_btn.click(fn=greet, inputs=name, outputs=output)
    name.submit(fn=greet, inputs=name, outputs=output)

if __name__ == "__main__":
    demo.launch()
