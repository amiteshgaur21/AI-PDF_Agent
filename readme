# 🧠 AI-PDF Agent

AI-PDF Agent is an Intelligent Document Processing (IDP) system that extracts, classifies, and structures data from PDFs such as invoices, contracts, and financial reports. Using OCR and LLM technologies, it converts unstructured PDF documents into structured formats like **JSON** and **CSV**, separating key entities like **Buyer**, **Seller**, **Invoice Amount**, and **Itemized Details**.

---

## 🚀 Features

- 🧠 **LLM-Based Understanding**: Uses LLM (via Ollama or LangChain) to extract semantic context from documents.
- 📄 **Structured Output**: Converts documents into machine-readable formats (JSON, CSV).
- 🔎 **Entity Separation**: Separates and identifies core fields like:
  - Seller Name & Address
  - Buyer Name & Address
  - Invoice Number & Date
  - Item Descriptions
  - Quantity, Price, Total Amount
- 🛡️ **Validation Layer**: Ensures extracted data is consistent and complete.
- 🗃️ **Database Logging (Optional)**: Store parsed data into databases for future access.
- 📤 **Export Support**: Export parsed data as downloadable `.json` or `.csv`.

---

## 💡 Use Cases

| Industry        | Use Case                                                                 |
|----------------|--------------------------------------------------------------------------|
| 🧾 Accounting     | Automated invoice processing and financial reconciliation                |
| 🏛️ Legal         | Contract parsing and clause extraction                                   |
| 🏥 Healthcare     | Extract patient and billing data from medical reports and PDFs           |
| 🏢 Enterprise     | Automate HR, procurement, and vendor document workflows                  |
| 🛍️ E-Commerce     | Extract product details from invoices or shipment manifests              |
| 🛠️ Manufacturing  | Extract part lists, vendor details, and batch info from delivery notes   |

---

## 🧠 Tech Stack

- **LLM**: Ollama + LangChain 
- **Backend**: Python
- **Data Export**: JSON, CSV
- **Containerization**: Docker 

---

## 📦 Output Format

### ✅ JSON Output
```json
{
  "invoice_number": "INV-20230801",
  "invoice_date": "2025-08-01",
  "seller": {
    "name": "ABC Pvt. Ltd.",
    "address": "123 Business Park, Sector 21, Mumbai, India",
    "gstin": "27ABCDE1234F1Z5"
  },
  "buyer": {
    "name": "XYZ Enterprises",
    "address": "456 Industrial Area, Delhi, India"
  },
  "items": [
    {
      "description": "AI Software License",
      "quantity": 1,
      "unit_price": 5000,
      "total": 5000
    }
  ],
  "total_amount": 5000
}
```

### ✅ CSV Example

``` CSV 
Invoice Number,Invoice Date,Seller,Buyer,Description,Quantity,Unit Price,Total
INV-20230801,01/08/2025,ABC Pvt. Ltd.,XYZ Enterprises,AI Software License,1,5000,5000
```

## 🏁 Getting Started

### 🔨 Clone the Repo


```
git clone https://github.com/amiteshgaur21/AI-PDF_Agent.git
cd ai_pdf_agent
```

## 📦 Install Dependencies

```
pip install -r requirements.txt
```

## ⚙️ Configure Settings


Update the following:

- `.env file` for API keys (if needed)

- `config.yaml` for OCR/LLM settings


## ▶️ Run the Agent

```
python main.py --input sample_invoice.pdf 
```

## 📈 Advantages
- ✅ Saves manual effort and time
- ✅ High accuracy in extracting structured information
- ✅ Ready for integration with ERP, CRM, or accounting systems
- ✅ Easy to adapt to new document templates
- ✅ Scalable and containerized (Docker-ready)


