# Use an official Python runtime as the base image
FROM python:3.9-alpine

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Install system dependencies
# RUN apt-get update \
#     && apt-get install -y --no-install-recommends \
#     && apt-get clean \
#     && rm -rf /var/lib/apt/lists/*

RUN apk update \
    && apk add --no-cache mysql-client mysql-dev gcc musl-dev libffi-dev


# Create and set the working directory in the container
WORKDIR /app

# Copy the requirements.txt file to the working directory
COPY requirements.txt /app/

# Install the project dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire Django project to the working directory
COPY . /app/
#COPY .env /app/.env

# Set DB and images volume
VOLUME /app/media

# Get database ready
RUN python manage.py makemigrations
RUN python manage.py makemigrations menu
#RUN python manage.py migrate --run-syncdb

# Expose port 80
EXPOSE 80


# Collect static files
# RUN python manage.py collectstatic --noinput

# Start Gunicorn process
CMD ["python", "manage.py", "runserver", "0.0.0.0:80"]

