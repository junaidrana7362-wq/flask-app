# Build context = repository root (app.py, controllers/, models/, ... live there)
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

COPY . .

# The app stores blog.db next to the code (/app/blog.db).
# Symlink it into /data so a Docker volume can persist the database.
RUN useradd --create-home appuser \
    && mkdir /data \
    && ln -s /data/blog.db /app/blog.db \
    && chown -R appuser:appuser /app /data

USER appuser
VOLUME /data
EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/')" || exit 1

# One worker: SQLite + init_db() at import time. Threads give concurrency.
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "--threads", "4", "app:app"]
