from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentLoader:
    def __init__(self):
        self.spitter = RecursiveCharacterTextSplitter(
            chunk_size = 1000, chunk_overlap = 200
        )

    def load(self, file_path : str, ):
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        return documents 

    def split(self, documents):
        return self.spitter.split_documents(documents)
        