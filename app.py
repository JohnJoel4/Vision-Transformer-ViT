import torch, gradio as gr
from transformers import pipeline
device = 0 if torch.cuda.is_available() else -1
classifier = pipeline("image-classification", model="google/vit-base-patch16-224", device=device)
def predict(image):
    return {x["label"]: x["score"] for x in classifier(image.convert("RGB"), top_k=5)}
gr.Interface(predict, gr.Image(type="pil"), gr.Label(num_top_classes=5), title="Vision Transformer (ViT)").launch()
