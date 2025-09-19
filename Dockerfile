# Use official Python image as the base
FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /app

# Copy all files from your project directory into the container
COPY . .

# Set the command to run your Python script with the correct URL
CMD ["python3", "read_html_table.py", 
"https://en.wikipedia.org/wiki/Comparison_of_programming_languages"]

