from langchain_community.document_loaders import PyPDFLoader
from pathlib import Path 

pdf_path  = Path(__file__).parent/"Nodejs.pdf"

def load_file(file_path=pdf_path):
    """
    Takes a PDF file path, returns a list of LangChain Document objects.
    """
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents