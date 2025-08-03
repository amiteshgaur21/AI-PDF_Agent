import logging
from pathlib import Path

def setup_logger():
    log_dir = Path("AI-PDF_Agent/output/logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=log_dir / "processing.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )
    return logging.getLogger("pdf_agent")

def get_logger():
    return logging.getLogger("pdf_agent")