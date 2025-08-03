def classify_document(text):
    if "invoice" in text.lower():
        return "invoice"
    elif "contract" in text.lower():
        return "contract"
    elif "ifsc" in text.lower():
        return "bank_statement"
    else:
        return "other"