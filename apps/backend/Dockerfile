FROM python:3.11-bookworm

WORKDIR /app

COPY . .

RUN pip install --upgrade pip \
    && pip install uv \
    && uv pip install . --system \
    && playwright install --with-deps

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
