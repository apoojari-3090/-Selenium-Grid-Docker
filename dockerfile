FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy tests
COPY tests/ tests/

# Run pytest in parallel (2 workers by default)
CMD ["pytest", "-n", "2", "--maxfail=1", "--disable-warnings", "-q"]
