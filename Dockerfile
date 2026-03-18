# Base image - official Python slim
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements first (layer caching)
COPY app/requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ .

# Set environment variable
ENV APP_ENV=production

# Expose port
EXPOSE 5000

# Run application
CMD ["python", "app.py"]
