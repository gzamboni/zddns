# Docker Setup for ZDDNS

This document explains how to run ZDDNS using Docker.

## Prerequisites

- Docker installed on your system
- Docker Compose (optional, but recommended)

## Configuration

Before running the container, you need to create a configuration file:

1. Create a `config` directory in the same location as your Dockerfile:

```bash
mkdir -p config
```

2. Copy the example configuration file to the config directory:

```bash
cp config-example.yaml config/config.yaml
```

3. Edit the configuration file with your Cloudflare credentials and settings:

```bash
nano config/config.yaml
```

## Running with Docker

### Using Docker Compose (Recommended)

1. Start the container:

```bash
docker-compose up -d
```

2. View logs:

```bash
docker-compose logs -f
```

3. Stop the container:

```bash
docker-compose down
```

### Using Docker CLI

1. Build the image:

```bash
docker build -t zddns .
```

2. Run the container:

```bash
docker run -d --name zddns -v $(pwd)/config:/config --restart unless-stopped zddns
```

3. View logs:

```bash
docker logs -f zddns
```

4. Stop the container:

```bash
docker stop zddns
docker rm zddns
```

## Docker Options

You can customize the container behavior by modifying the command:

### Run Once and Exit

```bash
docker run -v $(pwd)/config:/config zddns --once
```

Or in docker-compose.yml:
```yaml
command: --once
```

### Enable Verbose Logging

```bash
docker run -v $(pwd)/config:/config zddns --verbose
```

Or in docker-compose.yml:
```yaml
command: --verbose
```

### Show Current IP and Exit

```bash
docker run -v $(pwd)/config:/config zddns --show-ip
```

## Building Multi-Architecture Images

To build for multiple architectures (e.g., amd64, arm64):

```bash
docker buildx create --name mybuilder --use
docker buildx build --platform linux/amd64,linux/arm64 -t yourusername/zddns:latest --push .