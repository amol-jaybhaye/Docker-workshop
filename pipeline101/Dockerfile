# Use an official Python runtime as a parent image
FROM python:3.13.0-slim

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

#Run the command to install any needed packages specified in requirements.txt
ENTRYPOINT ["python", "tokenizer.py"]

#how to build the image: docker build -t tokenizer:latest .
#how to run the container: docker run -it --rm --name tokenizer tokenizer:latest
