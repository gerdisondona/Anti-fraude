# app.py

from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.core.credentials import AzureKeyCredential
from config import AZURE_FORM_RECOGNIZER_ENDPOINT, AZURE_FORM_RECOGNIZER_KEY, CUSTOM_MODEL_ID

def analisar_documento(caminho_arquivo):
    client = DocumentAnalysisClient(
        endpoint=AZURE_FORM_RECOGNIZER_ENDPOINT,
        credential=AzureKeyCredential(AZURE_FORM_RECOGNIZER_KEY)
    )

    with open(caminho_arquivo, "rb") as f:
        poller = client.begin_analyze_document(model_id=CUSTOM_MODEL_ID, document=f)
        resultado = poller.result()

    for doc in resultado.documents:
        print(f"\nDocumento analisado com confiança: {doc.confidence}")
        for campo, valor in doc.fields.items():
            print(f"{campo}: {valor.value} (confiança: {valor.confidence})")

if __name__ == "__main__":
    caminho = "documentos/exemplo.pdf"  # Substitua pelo caminho do seu arquivo
    analisar_documento(caminho)
