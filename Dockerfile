# Use official Python image (like a clean computer with Python ready)
FROM python:3.12-slim

# Make a folder inside the container called /app
WORKDIR /app

# Copy your requirements.txt first (faster rebuilds)
COPY requirements.txt .

# Install all your packages (Django, channels, etc.)
RUN pip install --no-cache-dir -r requirements.txt

# Now copy ALL your project files
COPY . .

# Expose port 8000 (where Django runs)
EXPOSE 8000

# Command to start Django server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]