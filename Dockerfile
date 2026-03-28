# ── Build stage ────────────────────────────────────────────────────────────
FROM python:3.12-slim AS base

# Security: run as non-root user
RUN groupadd --gid 1001 appuser && \
    useradd --uid 1001 --gid appuser --shell /bin/bash --create-home appuser

WORKDIR /app

# Install dependencies first (layer cache optimization)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY --chown=appuser:appuser . .

# Switch to non-root user
USER appuser

# ── Runtime config ──────────────────────────────────────────────────────────
ENV FLASK_APP=app.py
ENV FLASK_DEBUG=false
ENV PORT=8000

EXPOSE 8000

# Gunicorn: 2 workers per CPU core, 4 threads each
CMD ["gunicorn", \
     "--bind", "0.0.0.0:8000", \
     "--workers", "2", \
     "--threads", "4", \
     "--timeout", "60", \
     "--access-logfile", "-", \
     "--error-logfile", "-", \
     "app:app"]
