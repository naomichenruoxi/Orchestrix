FROM python:3.11-slim

WORKDIR /app

COPY backend /app/backend
COPY backend/requirements.txt /app/requirements.txt

RUN pip install --no-cache-dir -r /app/requirements.txt

ENV GEMINI_API_KEY=${GEMINI_API_KEY}
ENV PYTHONPATH=/app

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
