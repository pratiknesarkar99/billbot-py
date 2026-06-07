from langchain.tools import tool


@tool
def parse_bill(bill_text: str) -> str:
    """
    Extracts and structures key information from raw bill text.
    Use this after loading a bill to identify amounts, dates, charges, and provider details.
    """
    if not bill_text or len(bill_text.strip()) < 20:
        return "Error: Bill text is too short or empty. Please load a bill first."

    return f"""
Parse the following bill and extract this information in a clean structured format:

- Provider / Company name
- Account number
- Billing period (start and end dates)
- Due date
- Each individual charge with its label and amount
- Total amount due
- Any usage data (e.g. kWh, gallons, minutes)
- Any previous balance or credits

Bill content:
{bill_text}

Present the extracted information clearly, using plain English that a non-technical person can understand.
"""