from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path="dummy.csv", encoding="utf-8")
docs = loader.load()

for doc in docs:
    print(doc.page_content) 