# config.py

import os

# Endpoint e chave do Azure AI Document Intelligence
AZURE_FORM_RECOGNIZER_ENDPOINT = os.getenv("AZURE_FORM_RECOGNIZER_ENDPOINT", "https://<seu-endpoint>.cognitiveservices.azure.com/")
AZURE_FORM_RECOGNIZER_KEY = os.getenv("AZURE_FORM_RECOGNIZER_KEY", "<sua-chave-de-api>")

# ID do modelo personalizado treinado
CUSTOM_MODEL_ID = os.getenv("CUSTOM_MODEL_ID", "<seu-modelo-id>")
