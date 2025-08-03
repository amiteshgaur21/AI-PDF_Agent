import json
from processor.utils import run_ollama, export_to_csv, save_json
from processor.doc_classifier import classify_document
from processor.validator import validate_fields
from processor.logger import get_logger
from processor.extract_json import extract_json_from_text   # Assuming this function exists in extract_json module  


logger = get_logger()

def process_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    classification = classify_document(text)
    logger.info(f"Detected Type: {classification}")
    print(f"Detected Type: {classification}")

    prompt = f"""
Extract fields from this {classification}:
- Date
- Tax ID
- Total Amount
Return valid JSON.

Text:
{text[:1500]}
"""
    print(f"Prompt: {prompt}")
    logger.info(f"Prompt: {prompt}")
    result = run_ollama(prompt)
    print(f"Result: {result}")

    try:
        extract_json_data = extract_json_from_text(result)  # Extract JSON from the result
        data = json.loads(extract_json_data)
        print(f"Extracted data: {data}")
    except json.JSONDecodeError:
        logger.error(f"Invalid JSON for {file_path.name}: {result}")
        return

    validated = validate_fields(data)

    print(f"Validated data: {validated} and {file_path.stem}")
    save_json(validated, file_path.stem)
    export_to_csv(validated, file_path.stem)
