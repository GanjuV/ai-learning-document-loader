from langchain_community.document_loaders import WebBaseLoader
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()  # Load environment variables from .env file

llm = HuggingFaceEndpoint(repo_id="mistralai/Mistral-7B-Instruct-v0.2", task="text-generation")
model = ChatHuggingFace(llm=llm)  # Initialize the HuggingFace Chat Model.

prompt = PromptTemplate(
    input_variables=["question", "text"],
    template="Answer the following question \n : {question} from the following text \n {text}",
)

parser = StrOutputParser()

loader = WebBaseLoader("https://www.amazon.com/Fire-Stick-Controller-streaming-bundle/dp/B0FYGT9V1F/?_encoding=UTF8&pd_rd_w=kHmyG&content-id=amzn1.sym.81f3d459-8539-4e28-bca1-16e9b4782e3e&pf_rd_p=81f3d459-8539-4e28-bca1-16e9b4782e3e&pf_rd_r=HS9VSS1GRPQ578ECZFS4&pd_rd_wg=fZupe&pd_rd_r=1640ccc0-e745-4962-892a-16fae6a9bd59&ref_=pd_hp_d_atf_dealz_sod")
docs = loader.load()

chain = prompt | model | parser
output = chain.invoke({"question": "What compatabilty of the product ?", "text": docs[0].page_content})
print(output)