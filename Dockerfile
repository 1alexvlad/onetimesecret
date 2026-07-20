FROM python:3.15-rc-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

COPY . .

RUN python -m uv sync --frozen --no-cache

EXPOSE 8000

CMD ["python", "-m", "uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
