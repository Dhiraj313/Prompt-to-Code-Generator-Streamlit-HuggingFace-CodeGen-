# main.py

# Step 1: Import libraries
import openai

# Step 2: Configure API key
openai.api_key = "YOUR_API_KEY_HERE"

# Step 3: (Optional) Model setup if needed

# ✅ Step 5: Create Code Generator Function
def generate_code(prompt, language="python"):
    """
    Takes a natural language prompt and generates code.
    language = "python", "bash", "cmd", etc.
    """
    full_prompt = f"Write a {language} script for this request:\n{prompt}"
    
    response = openai.Completion.create(
        engine="text-davinci-003",  # or gpt-4 if you have access
        prompt=full_prompt,
        max_tokens=200,
        temperature=0
    )
    return response.choices[0].text.strip()
