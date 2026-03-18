# Dockerized Application Deployment

## Overview
Hands-on Docker project — Flask web application containerized
and deployed using Docker and Docker Compose.

## Environment
- OS: Ubuntu 24.04 LTS (WSL2)
- Docker: 29.3.0
- Stack: Python 3.11 + Flask + Nginx

## Project Structure
````
dockerized-app-deployment/
├── app/
│   ├── app.py              # Flask application
│   └── requirements.txt    # Python dependencies
├── Dockerfile              # Container build instructions
├── docker-compose.yml      # Multi-container config
├── .dockerignore           # Files excluded from build
├── README.md               # Project documentation
└── troubleshooting-log.md  # Issues and resolutions
````

## What Was Built
- Flask web application containerized with Docker
- Custom Dockerfile with layer caching optimization
- Multi-container setup using Docker Compose
- Environment variable configuration at runtime
- Port mapping and service exposure
- Container lifecycle management

## Key Commands Used
# Build image
docker build -t flask-app:v1 .

# Run container
docker run -d -p 5000:5000 --name flask-container flask-app:v1

# Check running containers
docker ps

# Check all containers including stopped
docker ps -a

# View logs
docker logs flask-container

# Resource usage
docker stats flask-container --no-stream

# Stop and remove
docker stop flask-container
docker rm flask-container

# Docker Compose
docker compose up -d
docker compose ps
docker compose down

## Scenarios Practiced

### Scenario 1 - Container Crash Recovery
- Simulated: docker stop flask-container
- Symptom: Connection refused on port 5000
- Investigation: docker ps -a showed Exited (137)
- Resolution: docker start flask-container
- Learning: Exit code 137 = container killed by SIGKILL

### Scenario 2 - Wrong Port Mapping
- Simulated: Container mapped to port 9090 instead of 5000
- Symptom: App not accessible on expected port
- Investigation: docker ps showed wrong port mapping
- Resolution: Redeploy with correct -p flag
- Learning: Always verify port mapping after deployment

### Scenario 3 - Environment Variables
- Demonstrated: Same image running as staging vs production
- Method: -e APP_ENV=staging at runtime
- Learning: One image, multiple environments, zero code changes

## Skills Demonstrated
- Dockerfile writing and optimization
- Docker image build and management
- Container lifecycle management
- Port mapping and networking
- Environment variable configuration
- Multi-container orchestration with Docker Compose
- Log inspection and monitoring
- Troubleshooting container issues
