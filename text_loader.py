from langchain_community.document_loaders import TextLoader
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()  # Load environment variables from .env file

llm = HuggingFaceEndpoint(repo_id="mistralai/Mistral-7B-Instruct-v0.2", task="text-generation")
model = ChatHuggingFace(llm=llm)  # Initialize the HuggingFace Chat Model.

prompt = PromptTemplate(
    input_variables=["text"],
    template="Write a summary of the following text : {text}",
)

parser = StrOutputParser()
loader = TextLoader("example.txt", encoding="utf-8")
documents = loader.load()

chain = prompt | model | parser
output = chain.invoke(documents[0].page_content)
print(output)