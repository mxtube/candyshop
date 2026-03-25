FROM python:3.11-alpine AS base

ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_HTTP_TIMEOUT=45 \
    UV_HTTP_RETRIES=5 \
    PATH="/opt/venv/bin:$PATH" \
    PYTHON_PATH=/code/app

WORKDIR /code

RUN pip install --no-cache-dir uv
RUN uv pip install --system --no-cache-dir --upgrade setuptools

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-group tests --no-install-project

COPY src app

FROM base AS prod

WORKDIR /code/app
CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


FROM base AS migrations

WORKDIR /code
COPY alembic.ini .
COPY database database

CMD ["uv", "run", "alembic", "upgrade", "head"]
