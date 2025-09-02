from transformers import pipeline

# Load a code generation model
generator = pipeline("text-generation", model="Salesforce/codegen-350M-mono")

def generate_code(prompt):
    result = generator(prompt, max_length=200, num_return_sequences=1)
    return result[0]["generated_text"]
