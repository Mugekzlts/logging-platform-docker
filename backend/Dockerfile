# 1. Start with a lightweight Python base image
FROM python:3.9-slim

# 2. Create a folder inside the container called /app
WORKDIR /app

# 3. Copy the shopping list from our computer to the container
COPY requirements.txt .

# 4. Install the libraries
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of our code (main.py) into the container
COPY . .

# 6. The command to start the API when the container runs
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
