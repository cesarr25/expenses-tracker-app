#!/bin/bash
# Script to setup backend environment locally

echo "Setting up Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "Installing dependencies..."
pip install -r requirements.txt

echo "To run tests:"
echo "source venv/bin/activate && pytest tests/test_backend.py"

echo "To start backend server:"
echo "source venv/bin/activate && uvicorn app.main:app --reload"
