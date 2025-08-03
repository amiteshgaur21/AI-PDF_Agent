import json
import re

# Full string including extra description and JSON
# input_text = """
# Here is the extracted data in JSON format:

# json
# {
#   "date": "01/08/2025",
#   "tax_id": {
#     "seller": "27ABCDE1234F1Z5",
#     "buyer": "07XYZAB1234C1Z6"
#   },
#   "total_amount": "₹114165",
#   "invoice_number": "INV-20230801",
#   "due_date": "15/08/2025",
#   "purchase_order_no": "PO-789456",
#   "mode_of_payment": "Online Transfer",
#   "place_of_supply": "Delhi",
#   "state_code": "07"
# }

# Note that I've extracted the following fields:

# * Date
# * Tax ID for Seller and Buyer
# * Total Amount
# * Invoice Number
# * Due Date
# * Purchase Order No.
# * Mode of Payment
# * Place of Supply
# * State Code
# """


def extract_json_from_text(input_text):
  # Use regex to extract the JSON part between the first `{` and the matching `}`
  match = re.search(r'\{.*\}', input_text, re.DOTALL)
  if match:
      json_str = match.group(0)
      try:
          extracted_data = json.loads(json_str)
          print("Extracted JSON:", extracted_data)
      except json.JSONDecodeError as e:
          print("Failed to decode JSON:", e)
  else:
      print("No JSON object found.")
  return json_str if match else None
