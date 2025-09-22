# 🚀 Projeto: Analisador STRIDE com Azure OpenAI

Este projeto faz parte do desafio da **DIO** e tem como objetivo criar uma API em **Python + FastAPI** que recebe uma **imagem de arquitetura de sistema** e retorna uma **análise de ameaças baseada na metodologia STRIDE** usando o **Azure OpenAI**.

---

## 🛠️ Tecnologias utilizadas
- Python 3.10+
- FastAPI
- Uvicorn
- Azure OpenAI
- Prompt Engineering

---

## 📂 Como rodar o projeto

1. Clone este repositório:
   ```bash
   git clone https://github.com/seu-usuario/nome-do-repo.git
   cd nome-do-repo

2. Crie um ambiente virtual:

python -m venv .venv
.venv\Scripts\activate  # no Windows
source .venv/bin/activate  # no Linux/Mac

3. Instale as dependências:

pip install -r requirements.txt

4. Configure suas variáveis de ambiente:

setx AZURE_OPENAI_KEY "sua_chave_aqui"
setx AZURE_OPENAI_ENDPOINT "https://seu-endpoint.openai.azure.com/"

5. Rode o servidor:

uvicorn main:app --reload