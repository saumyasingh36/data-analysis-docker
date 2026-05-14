# Use the official Python slim image as a base
FROM python:3.11-slim

# Set environment variables to prevent Python from writing .pyc files
# and to ensure stdout and stderr are printed directly to the console
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code and data into the container
COPY . .

# Command to run the application
CMD ["python", "analysis.py"]
