from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader


loader = DirectoryLoader(path="books", glob="*.pdf", show_progress=True, loader_cls=PyPDFLoader)
# documents = loader.load()
documents = loader.lazy_load()  # Use lazy loading to load documents one at a time.

for document in documents:
    print(document.metadata)  # Print the first 100 characters of each document's content.