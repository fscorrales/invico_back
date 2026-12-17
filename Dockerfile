# syntax=docker/dockerfile:1
# -------------------------------------------------------------
# INVICO BACK - Imagen de producción (Cloud Run / Railway / Koyeb)
# Build:  docker build -t invico-back .
# Run:    docker run -e PORT=8080 -e DB_URI=... -e JWT_SECRET=... -p 8080:8080 invico-back
# -------------------------------------------------------------
FROM python:3.12-slim

# Poetry 2.x (requerido por poetry-core>=2.0.0 en pyproject.toml)
# Verificado: 2.5.3 instala desde poetry.lock actual con --only main --no-root
ARG POETRY_VERSION=2.5.3

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_CREATE=false \
    POETRY_CACHE_DIR=/tmp/poetry_cache

RUN pip install --no-cache-dir "poetry==${POETRY_VERSION}"

WORKDIR /app

# --- Capa 1: dependencias (cacheada mientras no cambien pyproject/poetry.lock) ---
COPY pyproject.toml poetry.lock ./
RUN poetry install --only main --no-root --no-cache \
    && rm -rf "$POETRY_CACHE_DIR"

# --- Capa 2: código de la aplicación ---
# .dockerignore excluye src/.env (secretos) y .venv/cache
COPY . .

EXPOSE 8080

# $PORT la inyecta la plataforma (Cloud Run=8080, Railway/Koyeb=puerto expuesto);
# fallback 8080 para ejecución local. Se descarta el group dev (ruff).
CMD ["sh", "-c", "exec uvicorn src.main:app --host 0.0.0.0 --port ${PORT:-8080} --loop asyncio"]