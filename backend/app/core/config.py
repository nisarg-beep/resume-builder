from pathlib import Path


class Settings:
    OLLAMA_URL = "http://localhost:11434/api/chat"
    MODEL_NAME = "hhao/qwen2.5-coder-tools:latest"

    GENERATED_HTML_DIR = Path("backend/generated/html")
    GENERATED_PDF_DIR = Path("backend/generated/pdf")


settings = Settings()