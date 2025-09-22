from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import openai
import os

app = FastAPI(title="Analisador STRIDE com Azure OpenAI")

# Configure a chave e endpoint do Azure OpenAI via variáveis de ambiente
openai.api_type = "azure"
openai.api_key = os.getenv("AZURE_OPENAI_KEY")  # Defina no seu sistema
openai.api_base = os.getenv("AZURE_OPENAI_ENDPOINT")
openai.api_version = "2024-05-01-preview"

@app.get("/")
def root():
    return {"message": "API rodando com sucesso 🚀 - Acesse /docs para interagir"}

@app.post("/analisar/")
async def analisar_arquitetura(file: UploadFile = File(...)):
    """
    Recebe uma imagem (ex: arquitetura de sistema),
    envia para o Azure OpenAI e retorna uma análise STRIDE.
    """
    try:
        # Lê o conteúdo da imagem
        image_bytes = await file.read()

        # Prompt para análise STRIDE
        prompt = """
        Você é um especialista em segurança. Analise a imagem de arquitetura fornecida
        e gere uma análise de ameaças com base na metodologia STRIDE:
        - Spoofing
        - Tampering
        - Repudiation
        - Information Disclosure
        - Denial of Service
        - Elevation of Privilege
        """

        # Exemplo de chamada ao Azure OpenAI (vision-capable)
        response = openai.ChatCompletion.create(
            engine="gpt-4o-mini",  # substitua pelo nome do seu deployment no Azure
            messages=[
                {"role": "system", "content": "Você é um assistente de segurança especializado em STRIDE."},
                {"role": "user", "content": prompt},
                {"role": "user", "content": [{"type": "image_url", "image_url": {"url": "data:image/png;base64,"}}]},
            ]
        )

        analise = response["choices"][0]["message"]["content"]

        return JSONResponse(content={"analise_stride": analise})

    except Exception as e:
        return JSONResponse(status_code=500, content={"erro": str(e)})
