import gradio as gr

def double(x):
    return x * 2

simple_app = gr.Interface(
    fn=double,
    inputs=gr.Number(label="입력값"),
    outputs=gr.Number(label="결과값"),
    title="숫자 두 배 계산기"
)

with gr.Blocks() as advanced_app:
    gr.Markdown("# Blocks 기반 앱")
    num_input = gr.Number(label="입력")
    double_btn = gr.Button("계산하기")
    result_output = gr.Number(label="결과")
    double_btn.click(double, inputs=num_input, outputs=result_output)

if __name__ == "__main__":
    advanced_app.launch()
