# 1. Start from an official, small Python image
FROM python:3.12-slim

# 2. Python settings: don't write .pyc files, print logs immediately
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 3. All following commands run inside /app in the container
WORKDIR /app

# 4. Install dependencies first (this layer is cached until requirements.txt changes)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the application code
COPY app ./app

# 6. Security: don't run as root
RUN useradd --create-home appuser
USER appuser

# 7. Document the port and define how to start the app
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]