# Use official Python slim image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy requirements and code
COPY requirements.txt .
COPY scraper.py .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run the scraper
CMD ["python", "scraper.py"]
