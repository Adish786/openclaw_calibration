# One-time script to download real PDFs if needed
import requests
from config.settings import RAW_DIR

def download_pdf(url, filename):
    response = requests.get(url)
    (RAW_DIR / filename).write_bytes(response.content)

if __name__ == "__main__":
    # Example (commented because URL may change)
    # download_pdf("https://www.ibama.gov.br/instrucao-normativa.pdf", "ibama_permit.pdf")
    print("Run with real URLs as needed.")