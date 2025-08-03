import pdfplumber

output_dir = "AI-PDF_Agent/data/sample_txt/"
pdf_folder_path = "AI-PDF_Agent/data/sample_pdfs/"

def convert_pdf_to_txt(pdf_path, txt_path):
    with pdfplumber.open(pdf_path) as pdf, open(txt_path, 'w', encoding='utf-8') as f:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                f.write(text + '\n')
    print(f"✅ Text extracted and saved to: {txt_path}")

# Example usage
convert_pdf_to_txt(f"{pdf_folder_path}invoice_sample.pdf", f"{output_dir}output_invoice.txt")
