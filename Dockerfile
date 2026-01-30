# Stage 1: Build (Onde preparamos o terreno)
FROM python:3.11-slim as builder

RUN pip install poetry
WORKDIR /app

# Copiamos apenas o necessário para instalar as dependências
COPY pyproject.toml poetry.lock ./

# Geramos o requirements.txt sem instalar o poetry na imagem final
RUN poetry export -f requirements.txt > requirements.txt

# Stage 2: Runtime (A imagem que vai para produção)
FROM python:3.11-slim

WORKDIR /app

# Instalamos as dependências de forma otimizada
COPY --from=builder /app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos o código da pasta src
COPY . .

# Comando para rodar a API usando o caminho correto da sua estrutura
CMD ["uvicorn", "src.transational_notifier.main:app", "--host", "0.0.0.0", "--port", "8000"]