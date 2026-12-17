# syntax=docker/dockerfile:1

FROM ghcr.io/astral-sh/uv:0.13.15-python3.15-trixie-slim AS base

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    PATH="/opt/venv/bin:$PATH"

# Cache dependency installation independently of source changes.
COPY pyproject.toml uv.lock ./

RUN --mount=type=cache,id=uv-cache,target=/root/.cache/uv \
    uv sync --locked --no-dev --no-install-project

COPY . .


# Development: editable installation with development dependencies.
FROM base AS dev

RUN --mount=type=cache,id=uv-cache,target=/root/.cache/uv \
    uv sync --locked

EXPOSE 8000

CMD ["uv", "run", "--locked", "--exact", "backend"]


# Production build: install a self-contained copy of the package.
FROM base AS prod-build

RUN --mount=type=cache,id=uv-cache,target=/root/.cache/uv \
    uv sync --locked --no-dev --no-editable --compile-bytecode


# Production runtime: only Python and the installed environment.
FROM python:3.15-slim-trixie AS prod

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH"

RUN useradd --no-create-home --uid 10001 app

COPY --from=prod-build /opt/venv /opt/venv

USER app

EXPOSE 8000

CMD ["backend"]
