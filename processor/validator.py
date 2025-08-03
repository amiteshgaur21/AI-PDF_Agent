import re

def validate_fields(data):
    def valid_date(value):
        return bool(re.match(r"\d{2}/\d{2}/\d{4}", value))

    def valid_tax_id(value):
        return bool(re.match(r"[A-Z]{5}[0-9]{4}[A-Z]", value))

    if 'Date' in data and not valid_date(data['Date']):
        data['Date'] = 'Invalid'

    if 'Tax ID' in data and not valid_tax_id(data['Tax ID']):
        data['Tax ID'] = 'Invalid'

    return data