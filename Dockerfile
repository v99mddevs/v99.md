FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml .
COPY v99md/ ./v99md/
RUN pip install -e . --no-cache-dir
CMD ["python", "-c", "import v99md; print('v99.md ready')"]
