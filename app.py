import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI


# Model
model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.7
)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are an expert information analyst.

Your job is to read the given paragraph and extract only the most useful and meaningful information.

Instructions:
- Provide a concise summary
- Focus only on useful information
- Remove unnecessary details
- Extract key insights
- Format output in bullet points
"""),

    ("human", """
Here is the paragraph:

{paragraph}

Please provide a useful summary:
""")
])


# UI
st.title("🧠 Smart Paragraph Summarizer")
st.write("Give any paragraph and get useful summary")

para = st.text_area("Enter your paragraph", height=200)

if st.button("Generate Summary"):
    
    if para:
        final_prompt = prompt.invoke({"paragraph": para})
        response = model.invoke(final_prompt)

        st.subheader("📌 Useful Summary")
        st.write(response.content)

    else:
        st.warning("Please enter paragraph")