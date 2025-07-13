FROM mcr.microsoft.com/playwright/python:v1.45.0-jammy

WORKDIR /app

COPY . .

RUN pip install --upgrade pip \
    && pip install uv \
    && uv pip install . --system \
    && playwright install

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
