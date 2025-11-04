# with claude help

FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# FROM python:3.13-slim AS base
# 
# ENV PYTHONUNBUFFERED=1 \
#     PYTHONDONTWRITEBYTECODE=1 \
#     PIP_NO_CACHE_DIR=1 \
#     PIP_DISABLE_PIP_VERSION_CHECK=1
# 
# WORKDIR /app
# 
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     && rm -rf /var/lib/apt/lists/*
# 
# RUN groupadd -r appuser && useradd -r -g appuser appuser
# 
# FROM base AS dependencies
# 
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt
# 
# FROM base AS production
# 
# COPY --from=dependencies /usr/local/lib/python3.13/site-packages /usr/local/lib/python3.13/site-packages
# COPY --from=dependencies /usr/local/bin /usr/local/bin
# 
# COPY --chown=appuser:appuser . .
# 
# USER appuser
# 
# EXPOSE 8000
# 
# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]