# 1. Use an official Python image as the base
FROM python:3.11-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy the dependencies file into the container
COPY requirements.txt .

# 4. Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your application code into the container
# This will also copy the new 'templates' folder
COPY . .

# 6. Expose the port that the Flask app runs on
EXPOSE 5000

# 7. The command to run when the container starts
CMD ["flask", "run", "--host=0.0.0.0"]