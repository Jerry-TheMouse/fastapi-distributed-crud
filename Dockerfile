FROM python:3.11-slim

WORKDIR /app

# system deps (minimal)
RUN pip install --no-cache-dir -U pip

COPY pyproject.toml /app/pyproject.toml

# Install deps (no poetry, keep simple)
RUN pip install --no-cache-dir .

COPY app /app/app
COPY tests /app/tests

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]