#!/bin/bash
# Simple startup script for the Python application

echo "Starting Deploy Test Application..."

# Check if Python 3 is available
if command -v python3 &> /dev/null; then
    echo "Using python3"
    python3 -m pip install -r requirements.txt
    python3 run.py
elif command -v python &> /dev/null; then
    echo "Using python"
    python -m pip install -r requirements.txt
    python run.py
else
    echo "Python not found. Please install Python 3.x"
    exit 1
fi
