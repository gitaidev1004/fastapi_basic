import gradio as gr
import numpy as np
from PIL import Image

def invert_image(img: Image.Image):
    arr = np.array(img)
    inv = 255 - arr
    return Image.fromarray(inv)

demo = gr.Interface(fn=invert_image, inputs=gr.Image(type="pil"), outputs=gr.Image(type="pil"))
if __name__ == "__main__":
    demo.launch()
