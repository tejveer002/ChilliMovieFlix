FROM python:3.11-slim

WORKDIR /app

# Install build deps and Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

ENV PYTHONUNBUFFERED=1

EXPOSE 5000

# Use Flask dev server (requires FLASK_APP env provided by compose)
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]