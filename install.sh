#!/bin/bash
# Installation script for ZDDNS using Poetry

set -e

# Check if asdf is installed (for Python and Poetry version management)
if command -v asdf &> /dev/null; then
    echo "Using Python and Poetry versions managed by asdf..."
    asdf install
    asdf reshim
else
    # If asdf is not installed, check if Poetry is installed
    if ! command -v poetry &> /dev/null; then
        echo "Poetry is not installed. Installing Poetry..."
        curl -sSL https://install.python-poetry.org | python3 -
        # Add Poetry to PATH for the current session
        export PATH="$HOME/.local/bin:$PATH"
    fi
fi

# Install the package with Poetry
echo "Installing ZDDNS with Poetry..."
poetry install

# Create config directory if it doesn't exist
CONFIG_DIR="$HOME/.config/zddns"
if [ ! -d "$CONFIG_DIR" ]; then
    echo "Creating config directory at $CONFIG_DIR..."
    mkdir -p "$CONFIG_DIR"
fi

# Copy example config if it doesn't exist
CONFIG_FILE="$CONFIG_DIR/config.yaml"
if [ ! -f "$CONFIG_FILE" ]; then
    echo "Copying example configuration to $CONFIG_FILE..."
    cp config-example.yaml "$CONFIG_FILE"
    echo "Please edit $CONFIG_FILE with your Cloudflare credentials."
fi

echo ""
echo "Installation complete!"
echo ""
echo "To use ZDDNS:"
echo "1. Edit your configuration at $CONFIG_FILE"
echo "2. Run 'poetry run zddns --help' to see available options"
echo ""
echo "You can run ZDDNS in the following ways:"
echo "- Run once: poetry run zddns --once"
echo "- Run continuously: poetry run zddns"
echo "- Show current IP: poetry run zddns --show-ip"
echo ""
echo "Alternatively, you can activate the Poetry environment with 'poetry shell'"
echo "and then run the commands without the 'poetry run' prefix."
echo ""