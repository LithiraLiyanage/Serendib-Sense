FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
WORKDIR /app
COPY requirements-api.txt requirements-transformer.txt ./
RUN python -m pip install --no-cache-dir -r requirements-api.txt -r requirements-transformer.txt
RUN groupadd --system app && useradd --system --gid app --create-home app
COPY --chown=app:app backend/ backend/
COPY --chown=app:app src/ src/
COPY --chown=app:app reports/final_research_results.json reports/final_research_results.json
RUN mkdir -p /app/models && chown app:app /app/models
USER app
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
