import os
from langchain.tools import tool
from pypdf import PdfReader


def _read_file(file_path: str) -> str:
    file_path = file_path.strip().strip("'\"")
    if not os.path.exists(file_path):
        return None

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    elif ext == ".pdf":
        reader = PdfReader(file_path)
        pages = [page.extract_text() for page in reader.pages if page.extract_text()]
        return "\n".join(pages) if pages else None

    return None


@tool
def compare_bills(file_path_1: str, file_path_2: str) -> str:
    """
    Compares two bills from two different file paths and highlights differences
    in charges, usage, and totals. Use this when the user wants to compare
    two bills or check if their bill went up or down.
    """
    bill1 = _read_file(file_path_1)
    bill2 = _read_file(file_path_2)

    if not bill1:
        return f"Error: Could not read first bill at '{file_path_1}'."
    if not bill2:
        return f"Error: Could not read second bill at '{file_path_2}'."

    return f"""
Compare these two bills and explain the differences in plain English:

- Which charges increased and by how much
- Which charges decreased and by how much
- Difference in total amount due
- Difference in usage if available
- Any new charges or missing charges between the two bills
- A simple verdict: did the bill go up, down, or stay the same and by how much

Bill 1:
{bill1}

---

Bill 2:
{bill2}

Keep the explanation simple enough for someone with no financial or technical background.
"""