# ── Stage 1: зависимости ─────────────────────────────────────────────────────
FROM python:3.12-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Копируем только файлы зависимостей — слой кешируется пока они не меняются
COPY pyproject.toml uv.lock ./

# Устанавливаем зависимости в .venv (без самого проекта)
RUN uv sync --frozen --no-dev --no-install-project

# ── Stage 2: финальный образ ──────────────────────────────────────────────────
FROM python:3.12-slim

WORKDIR /app

# Копируем только venv из builder
COPY --from=builder /app/.venv /app/.venv

# Копируем код
COPY bot/ bot/
COPY main.py .

# Папка для SQLite-базы и docx-шаблонов (монтируется снаружи)
RUN mkdir -p data

# Непривилегированный пользователь
RUN useradd -m -u 1000 botuser && chown -R botuser:botuser /app
USER botuser

ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

VOLUME ["/app/data"]

CMD ["python", "-m", "bot"]
