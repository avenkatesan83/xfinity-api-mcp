# Use a stable Python base image.
FROM python:3.13-slim-bookworm

# Set environment variables to optimize Python performance
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
# Ensure the PORT variable is available to the application
ENV PORT=8080

# Set the working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install dependencies
COPY requirements.txt .
# Note: Ensure requirements.txt contains 'fastmcp[sse]' or 'starlette' and 'uvicorn'
RUN pip install --no-cache-dir -r requirements.txt

# Copy the server code
COPY . .

# Cloud Run expects the container to listen on $PORT
EXPOSE 8080

# Run the MCP server
CMD ["python", "main.py"]
#CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]