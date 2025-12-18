# Usa uma imagem leve do Python
FROM python:3.10-slim

# Evita que o Python crie arquivos .pyc e bufferize logs
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Define a pasta de trabalho dentro do container
WORKDIR /app

# Instala dependências do sistema necessárias para o Postgres
RUN apt-get update && apt-get install -y libpq-dev gcc

# Copia e instala as dependências do Python
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copia o restante do projeto para dentro do container
COPY . /app/

# Comando para rodar o servidor quando o container subir
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]