import spaces
import torch
from PIL import Image, ImageOps
import gradio as gr
from diffusers import StableDiffusionImg2ImgPipeline

MODEL_ID = "stabilityai/sd-turbo"
# ZeroGPU requires model placement at module scope. The GPU is virtualized
# during startup and allocated when the decorated function is called.
pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float16,
    safety_checker=None,
    requires_safety_checker=False,
)
pipe.to("cuda")
pipe.set_progress_bar_config(disable=True)

@spaces.GPU(duration=120)
def transform(image: Image.Image, prompt: str):
    if image is None:
        raise gr.Error("Pehle photo upload karein.")
    if not prompt or not prompt.strip():
        raise gr.Error("Scene prompt khali nahi ho sakta.")
    image = ImageOps.exif_transpose(image).convert("RGB")
    scale = min(512 / image.width, 512 / image.height, 1.0)
    width = max(256, (int(image.width * scale) // 8) * 8)
    height = max(256, (int(image.height * scale) // 8) * 8)
    image = image.resize((width, height), Image.Resampling.LANCZOS)
    with torch.inference_mode():
        result = pipe(
            prompt=prompt.strip(),
            image=image,
            strength=0.68,
            num_inference_steps=4,
            guidance_scale=0.0,
        ).images[0]
    return result

with gr.Blocks(title="AI Photo Studio Free Image Transformation") as demo:
    gr.Markdown("# AI Photo Studio — Free Image Transformation\nUpload a portrait and generate a new scene. Free ZeroGPU quota and queue limits apply. Results may not preserve exact facial identity.")
    with gr.Row():
        source = gr.Image(type="pil", label="Upload photo")
        output = gr.Image(type="pil", label="Transformed result")
    prompt = gr.Textbox(label="Scene prompt", lines=6, placeholder="Describe the new realistic scene...")
    run = gr.Button("Generate transformation", variant="primary")
    run.click(transform, inputs=[source, prompt], outputs=output, api_name="transform")

demo.queue(max_size=8).launch()
