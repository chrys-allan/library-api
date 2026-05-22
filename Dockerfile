# define the base image
FROM python:3.13-slim

# set the working directory inside the container
WORKDIR /app

# copy the requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt 

# copy the rest of your application code
COPY . .

# define the command to run your app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
