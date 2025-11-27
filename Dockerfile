# Use official Python image
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /task

# Copy all files from your project into the container
COPY . .

# Install Python dependencies (pytest for tests)
RUN pip install pytest

# Default command to run when container starts
CMD ["python", "task_runner/analyzer.py"]
