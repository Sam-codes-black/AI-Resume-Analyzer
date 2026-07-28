import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("AI Resume Analyzer")

resume = st.text_area("Paste your resume here")

if st.button("Analyze Resume"):
    st.write("Analyzing...")

    prompt = f"""
You are an experienced HR recruiter.

Analyze this resume and provide:

1. Strengths
2. Weaknesses
3. Missing Skills
4. ATS Score out of 100
5. Suggestions for improvement

Resume:
{resume}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    st.subheader("Analysis Result")
    st.write(response.choices[0].message.content)