from langchain.prompts import PromptTemplate
from langchain.chat_models import ChatOpenAI

template = """You are a helpful assistant that translates {input_language} to {output_language}.
Translate the following text:
{input_text}
"""

prompt = PromptTemplate(
    input_variables=["input_language", "output_language", "input_text"],
    template=template
)

chat = ChatOpenAI(
    model="gpt-4",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

chain = prompt | chat

response = chain.predict(
    input_language="English",
    output_language="Spanish",
    input_text="Hello, how are you?"
)

print(response)
