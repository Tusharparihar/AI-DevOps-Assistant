
FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install fastapi uvicorn langchain langchain-openai

CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]FROM python:3.11-slim

WORKDIR /app

# Install curl
RUN apt-get update && apt-get install -y curl

# Install kubectl
RUN curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl" \
    && chmod +x kubectl \
    && mv kubectl /usr/local/bin/

COPY . .

RUN pip install fastapi uvicorn langchain langchain-openai

CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]