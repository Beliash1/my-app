# Flask Docker Application

A simple Flask web application containerized with Docker and orchestrated using Docker Compose.

## Features

* Flask web application
* Docker containerization
* Docker Compose configuration
* Persistent data using Docker Volumes
* Easy local deployment

## Technologies

* Python
* Flask
* Docker
* Docker Compose

## Project Structure

```text
.
├── app.py
├── Dockerfile
├── docker-compose.yml
└── data/
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/Beliash1/my-app.git
cd my-app
```

Build and start the application:

```bash
docker compose up --build
```

Stop the application:

```bash
docker compose down
```

## Learning Objectives

This project demonstrates:

* Building Docker images
* Running multi-container applications
* Using Docker Compose
* Managing persistent storage with Docker Volumes
