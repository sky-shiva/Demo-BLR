# Dockerfile for Smart Task Manager
# Use Python 3.12 slim image as base
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Install system dependencies (if needed)
# No additional system dependencies required for this project

# Copy requirements.txt first to leverage Docker cache
COPY code/src/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application source code
COPY code/src/ ./src/
COPY code/static/ ./static/

# Expose port 8000 for the FastAPI application
EXPOSE 8000

# Set environment variable to ensure Python output is not buffered
ENV PYTHONUNBUFFERED=1

# Set Python path to include /app so that src can be imported as a package
ENV PYTHONPATH=/app

# Start the FastAPI application using Uvicorn
# Listen on 0.0.0.0 to accept connections from outside the container
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]