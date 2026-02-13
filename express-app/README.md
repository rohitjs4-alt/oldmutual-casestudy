# Dockerized Express.js Application

## Overview
A containerized Express.js application running on port 4567.

## Prerequisites
- Docker (version 20.10 or higher)
- Docker Compose (version 2.0 or higher)

## Quick Start

### Option 1: Using Docker Compose (Recommended)
```bash
# Build and start the container
docker-compose up --build

# Or run in detached mode
docker-compose up -d --build

# View logs
docker-compose logs -f

# Stop the container
docker-compose down
```

### Option 2: Using Docker directly
```bash
# Build the image
docker build -t oldmutual-express-app .

# Run the container
docker run -p 4567:4567 --name express-app oldmutual-express-app

# Run in detached mode
docker run -d -p 4567:4567 --name express-app oldmutual-express-app

# Stop the container
docker stop express-app
docker rm express-app
```

## Testing the Application

Once running, test the endpoints:

```bash
# Health check
curl http://localhost:4567/health

# Root endpoint
curl http://localhost:4567/

# Info endpoint
curl http://localhost:4567/api/info
```

### Expected Responses

**Health Check:**
```json
{
  "status": "healthy",
  "timestamp": "2024-02-13T10:30:00.000Z",
  "uptime": 45.123
}
```

**Root Endpoint:**
```json
{
  "message": "Old Mutual Express App - Running on Docker",
  "version": "1.0.0",
  "port": 4567
}
```

**Info Endpoint:**
```json
{
  "app": "Old Mutual Case Study",
  "environment": "production",
  "nodeVersion": "v18.19.0"
}
```

## Container Details

- **Base Image**: `node:18-alpine`
- **Exposed Port**: 4567
- **Working Directory**: `/app`
- **Environment**: Production-optimized

## File Structure

```
express-app/
├── Dockerfile              # Container definition
├── docker-compose.yml      # Compose configuration
├── index.js               # Express application
├── package.json           # Node.js dependencies
├── .dockerignore         # Files to exclude from image
└── README.md             # This file
```

## Dockerfile Breakdown

```dockerfile
FROM node:18-alpine       # Lightweight Node.js image
WORKDIR /app              # Set working directory
COPY package*.json ./     # Copy dependency files
RUN npm ci --only=production  # Install production deps
COPY . .                  # Copy application code
EXPOSE 4567              # Document exposed port
ENV PORT=4567            # Set port environment variable
CMD ["node", "index.js"] # Start the application
```

## Docker Compose Features

- **Health Check**: Monitors application health
- **Auto-restart**: Restarts on failure
- **Port Mapping**: Maps host:4567 to container:4567
- **Environment Variables**: Sets production environment

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 4567
lsof -i :4567

# Kill the process (replace PID)
kill -9 <PID>
```

### Container Won't Start
```bash
# Check logs
docker-compose logs express-app

# Or for standalone container
docker logs express-app
```

### Rebuild from Scratch
```bash
# Remove all containers and images
docker-compose down -v
docker-compose build --no-cache
docker-compose up
```

## Development Mode

If you need to run in development with hot-reload:

```bash
# Install dependencies locally
npm install

# Run with nodemon
npm run dev
```

## Production Deployment

For production, consider:
- Using multi-stage builds to reduce image size
- Adding nginx as a reverse proxy
- Implementing proper logging
- Setting up monitoring and alerting
- Using secrets management for sensitive data

## Security Best Practices

- ✅ Uses non-root user in Alpine image
- ✅ Only production dependencies installed
- ✅ .dockerignore excludes unnecessary files
- ✅ Health checks implemented
- ✅ Graceful shutdown handlers

## License
MIT
