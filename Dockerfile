# Use Python 3.9 as the base image
FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on

# Install Poetry
RUN pip install --no-cache-dir poetry==1.4.2

# Copy project files
COPY pyproject.toml poetry.lock* ./

# Configure Poetry to not create a virtual environment
RUN poetry config virtualenvs.create false

# Install dependencies
RUN poetry install --no-dev --no-interaction

# Copy application code
COPY zddns/ ./zddns/

# Create directory for config
RUN mkdir -p /config

# Set volume for configuration
VOLUME ["/config"]

# Set entrypoint
ENTRYPOINT ["python", "-m", "zddns.cli"]

# Default command (can be overridden)
CMD ["--config", "/config/config.yaml"]