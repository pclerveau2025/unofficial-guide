

import gradio as gr
from query import ask



demo = gr.Interface(
    fn = ask,
    inputs="text",
    outputs="text",
    title="The Unofficial Guide"
)

demo.launch()