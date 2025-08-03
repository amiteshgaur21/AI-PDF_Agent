import os
import json
import requests
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
OLLAMA_API_URL = os.getenv("OLLAMA_API_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

def run_ollama(prompt, model=OLLAMA_MODEL):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    try:
        res = requests.post(f"{OLLAMA_API_URL}/api/generate", json=payload)
        res.raise_for_status()
        return res.json().get("response", "{}")
    except Exception as e:
        print(f"[ERROR] Ollama API: {e}")
        return "{}"

def export_to_csv(data, filename):
    output_dir = Path("AI-PDF_Agent/output/csv_export")
    output_dir.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame([data])
    print(df)
    df.to_csv(output_dir/f"{filename}.csv", index=False)

def save_json(data, filename):
    output_dir = Path("AI-PDF_Agent/output/structured_json")
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir/f"{filename}.json", 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)