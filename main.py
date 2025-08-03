from pathlib import Path
import time
from processor.document_parser import process_file
from processor.logger import setup_logger

logger = setup_logger()
input_dir = Path("AI-PDF_Agent/data/sample_txt")
print(f"[INFO] Input directory: {input_dir.resolve()}")
input_dir.mkdir(parents=True, exist_ok=True)

for file in input_dir.glob("*.txt"):  # assuming PDFs already converted to .txt
    start = time.time()
    logger.info(f"[START] Processing {file.name}")
    process_file(file)
    logger.info(f"[DONE] {file.name} in {round(time.time() - start, 2)}s")