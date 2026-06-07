from langchain.tools import tool


@tool
def summarize_bill(bill_text: str) -> str:
    """
    Generates a friendly plain-English summary of a bill.
    Use this when the user wants a simple overview or explanation of their bill
    without getting into every detail.
    """
    if not bill_text or len(bill_text.strip()) < 20:
        return "Error: Bill text is too short or empty. Please load a bill first."

    return f"""
Read this bill and give a friendly, plain-English summary as if you're explaining it
to someone who has never read a utility bill before. Include:

- Who the bill is from and what it covers
- The total amount due and when it is due
- The biggest charges and what they mean in simple terms
- Whether anything looks unusual or worth questioning
- One or two tips if anything seems high

Bill:
{bill_text}

Be warm, clear, and avoid jargon. Assume the reader is smart but unfamiliar with billing terminology.
"""