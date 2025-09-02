import streamlit as st
from code_generator import generate_code  # import only the generator function

st.title("💻 Prompt to Code Generator")
st.write("Enter a prompt in natural language and generate Python code using CodeGen.")

# Input box for the user
user_input = st.text_area("Enter your prompt here:")

# Button to generate code
if st.button("Generate Code"):
    if user_input.strip() != "":
        with st.spinner("Generating code..."):
            generated_code = generate_code(user_input)
        st.subheader("Generated Code:")
        st.code(generated_code, language="python")
    else:
        st.warning("⚠️ Please enter a prompt before generating code.")
