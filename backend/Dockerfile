# ================================
# Step 1: base builder
# ================================
FROM python:3.11-slim AS builder

WORKDIR /app

# System deps (add audio if you need librosa/soundfile)
RUN apt-get update && apt-get install -y --no-install-recommends \
	build-essential \
	libsndfile1-dev \
	&& rm -rf /var/lib/apt/lists/*

# Copy requirement files
COPY requirements.txt .
COPY requirements-prod.txt .

# Install BOTH dev + prod requirements
RUN pip install --upgrade pip && \
	pip install -r requirements.txt && \
	pip install -r requirements-prod.txt

# Freeze exact Linux-compatible versions
RUN pip freeze > /requirements-prod-locked.txt

# ================================
# Step 2: final runtime image
# ================================
FROM python:3.11-slim

WORKDIR /app

# Copy installed site-packages from builder (Linux wheel compatible)
COPY --from=builder /usr/local /usr/local
COPY --from=builder /requirements-prod-locked.txt ./requirements-prod-locked.txt
COPY . .

EXPOSE 8000

# Start with Gunicorn + Uvicorn worker for robust production
CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "main:app", "--bind", "0.0.0.0:8000", "--workers", "4"]
