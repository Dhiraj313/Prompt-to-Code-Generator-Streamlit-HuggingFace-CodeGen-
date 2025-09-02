# model_loader.py

from transformers import pipeline

def load_model():
    """
    Loads a code generation model using Hugging Face's pipeline.
    You can change the model to another one if needed.
    """
    generator = pipeline("text-generation", model="gpt2")  # or another model like "Salesforce/codegen-350M-mono"
    return generator
