import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

# Streamlit Page Config
st.set_page_config(page_title="AI Code Reviewer", page_icon="🤖")

st.title("🤖 AI Code Reviewer")
st.write("Paste your code below and let Gemini review it.")

# Language Selection
language = st.selectbox(
    "Select Programming Language",
    [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "HTML",
        "CSS",
        "SQL"
    ]
)

# Code Input
code = st.text_area(
    "Paste Your Code",
    height=300,
    placeholder="Paste your code here..."
)

if st.button("Review Code"):

    if code.strip() == "":
        st.warning("Please paste some code.")
    else:

        prompt = f"""
You are an expert {language} code reviewer.

Review the following code and provide:

1. Overall Summary
2. Bugs
3. Syntax Errors
4. Logical Errors
5. Best Practices
6. Performance Improvements
7. Security Issues (if any)
8. Optimized Version of Code
9. Time Complexity
10. Space Complexity
11. Code Rating out of 10

Code:

{code}
"""

        with st.spinner("Reviewing Code..."):

            try:
                response = model.generate_content(prompt)

                st.success("Review Completed!")

                st.markdown(response.text)

            except Exception as e:
                st.error(f"Error: {e}")