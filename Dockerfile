FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONPATH=/app/src
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends graphviz curl && rm -rf /var/lib/apt/lists/*
COPY pyproject.toml README.md alembic.ini ./
COPY src ./src
COPY alembic ./alembic
RUN pip install --no-cache-dir .
COPY data ./data
COPY scripts ./scripts
RUN chmod +x /app/scripts/entrypoint.sh
EXPOSE 8000
CMD ["/app/scripts/entrypoint.sh"]
