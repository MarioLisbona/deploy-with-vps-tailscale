#!/usr/bin/env python3
"""
Simple script to run the Flask application
"""
from app import app

if __name__ == '__main__':
    print("Starting Deploy Test Application...")
    print("Access the app at: http://localhost:5000")
    print("Health check: http://localhost:5000/health")
    app.run(host='0.0.0.0', port=3003, debug=False)

