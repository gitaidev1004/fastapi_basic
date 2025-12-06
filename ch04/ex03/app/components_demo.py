import gradio as gr

def process_input(name, mood, intensity):
    return f"{name}님은 오늘 '{mood}'한 기분을 {intensity} 정도 느끼고 있군요!"

with gr.Blocks() as demo:
    gr.Markdown("## Gradio 컴포넌트 예제")
    name = gr.Textbox(label="이름 입력")
    mood = gr.Dropdown(choices=["기쁨", "슬픔", "분노", "평온"], label="현재 기분")
    intensity = gr.Slider(minimum=1, maximum=10, label="강도 (1~10)")
    btn = gr.Button("출력 생성")
    output = gr.Textbox(label="결과 메시지")
    btn.click(fn=process_input, inputs=[name, mood, intensity], outputs=output)

if __name__ == "__main__":
    demo.launch()
