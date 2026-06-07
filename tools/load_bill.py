import os
from langchain.tools import tool
from pypdf import PdfReader


@tool
def load_bill(file_path: str) -> str:
    """
    Loads a bill from a .txt or .pdf file and returns its raw text content.
    Use this when the user provides a file path to a bill.
    """
    file_path = file_path.strip().strip("'\"")

    if not os.path.exists(file_path):
        print(f"Attempting to read bill from: {file_path}")
        return f"Error: File not found at '{file_path}'. Please check the path and try again."

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        return f"Bill loaded successfully:\n\n{content}"

    elif ext == ".pdf":
        reader = PdfReader(file_path)
        pages = [page.extract_text() for page in reader.pages if page.extract_text()]
        if not pages:
            return "Error: Could not extract text from this PDF. It may be a scanned image."
        content = "\n".join(pages)
        return f"Bill loaded successfully:\n\n{content}"

    else:
        return f"Error: Unsupported file type '{ext}'. Please provide a .txt or .pdf file."