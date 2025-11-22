# WordShift Deployment Guide

This guide explains how to deploy WordShift on a server using Docker.

## Prerequisites

- A server with Docker and Docker Compose installed
- SSH access to the server
- Port 80 available (or modify the port in `docker-compose.yml`)

## Installation Steps

### 1. Install Docker (if not already installed)

On Ubuntu/Debian:
```bash
# Update package index
sudo apt-get update

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo apt-get install docker-compose-plugin

# Add your user to docker group (optional, to run without sudo)
sudo usermod -aG docker $USER
# Log out and back in for this to take effect
```

### 2. Transfer Files to Server

From your local machine, transfer the project to your server:

```bash
# Option 1: Using rsync
rsync -avz --exclude 'node_modules' --exclude 'venv' --exclude '__pycache__' \
  /home/joel/work/wordshift/ user@your-server-ip:/home/user/wordshift/

# Option 2: Using scp
scp -r /home/joel/work/wordshift user@your-server-ip:/home/user/

# Option 3: Using git (if you have a repository)
# On server:
git clone your-repository-url
cd wordshift
```

### 3. Build and Run with Docker Compose

SSH into your server and navigate to the project directory:

```bash
ssh user@your-server-ip
cd /home/user/wordshift
```

Build and start the containers:

```bash
# Build the Docker images
docker compose build

# Start the containers in detached mode
docker compose up -d

# Check if containers are running
docker compose ps
```

### 4. Access the Application

Open your browser and navigate to:
```
http://your-server-ip
```

## Management Commands

### View Logs
```bash
# View all logs
docker compose logs

# View backend logs
docker compose logs backend

# View frontend logs
docker compose logs frontend

# Follow logs in real-time
docker compose logs -f
```

### Stop the Application
```bash
docker compose down
```

### Restart the Application
```bash
docker compose restart
```

### Update the Application
```bash
# Pull latest changes (if using git)
git pull

# Rebuild and restart
docker compose down
docker compose build
docker compose up -d
```

### Remove Everything (including volumes)
```bash
docker compose down -v
```

## Configuration

### Change Port

To run on a different port, edit `docker-compose.yml`:

```yaml
frontend:
  ports:
    - "8080:80"  # Change 8080 to your desired port
```

### Enable HTTPS (Optional)

For production, you should enable HTTPS using Let's Encrypt:

1. Install certbot:
```bash
sudo apt-get install certbot
```

2. Obtain SSL certificate:
```bash
sudo certbot certonly --standalone -d your-domain.com
```

3. Update `docker-compose.yml` to mount certificates and expose port 443

4. Update `frontend/nginx.conf` to include SSL configuration

## Troubleshooting

### Container won't start
```bash
# Check logs for errors
docker compose logs backend
docker compose logs frontend

# Check if ports are already in use
sudo netstat -tlnp | grep :80
```

### Backend errors
```bash
# Enter backend container
docker compose exec backend bash

# Check Python dependencies
pip list

# Test the app manually
python -c "from main import process_documents; print('OK')"
```

### Frontend not loading
```bash
# Enter frontend container
docker compose exec frontend sh

# Check nginx configuration
nginx -t

# Check if files are present
ls -la /usr/share/nginx/html
```

### File upload fails
Check the client_max_body_size in `frontend/nginx.conf` (default is 50MB)

## Security Recommendations

1. **Use HTTPS** in production with proper SSL certificates
2. **Configure firewall** to only allow necessary ports
3. **Keep Docker updated** regularly
4. **Use environment variables** for sensitive configuration
5. **Set up monitoring** and log aggregation
6. **Regular backups** of any persistent data

## Performance Tuning

### Backend Workers
Edit `backend/Dockerfile` to adjust gunicorn workers:
```dockerfile
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "8", "--timeout", "120", "app:app"]
```

### Nginx Caching
Add caching directives to `frontend/nginx.conf` for static assets

## Support

For issues or questions, check the application logs first:
```bash
docker compose logs -f
```
