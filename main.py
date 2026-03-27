# def main():
#     print("Hello from rag-ft!")


# if __name__ == "__main__":
#     main()

# from urllib import response

from dotenv import load_dotenv

load_dotenv()

# from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(model="mistral-small-2506" ,temperature=0.7)

# prompt = ChatPromptTemplate.from_messages([
#     ("system", """
# You are an expert information analyst.

# Your job is to read the given paragraph and extract only the most useful and meaningful information.

# Instructions:
# - Provide a concise summary
# - Focus only on useful information
# - Remove unnecessary details
# - Extract key insights
# - Format output in bullet points
# """),

#     ("human", """
# Here is the paragraph:

# {paragraph}

# Please provide a useful summary:
# """)    ]
# )
# # prompt.format(foo="bar")

para = input("give your para:>>>")

# final_prompr = prompt.invoke({"paragraph": para})

response = model.invoke(para)

print("ANS--->>",response.content)