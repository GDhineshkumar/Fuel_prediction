#!/bin/bash

echo "========================================"
echo "FuelBlend AI - Unix Setup Script"
echo "========================================"
echo

echo "Checking prerequisites..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8 or higher"
    exit 1
fi
echo "✓ Python 3 is installed"

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "ERROR: Node.js is not installed or not in PATH"
    echo "Please install Node.js 18 or higher from https://nodejs.org"
    exit 1
fi
echo "✓ Node.js is installed"

echo
echo "Setting up Backend..."
cd Backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment and install dependencies
echo "Activating virtual environment and installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt

# Setup database
echo "Setting up database..."
python setup_database.py

echo
echo "Backend setup complete!"
echo

echo "Setting up Frontend..."
cd ../Frontend

# Install Node.js dependencies
echo "Installing Node.js dependencies..."
npm install

echo
echo "Frontend setup complete!"
echo

echo "========================================"
echo "Setup completed successfully!"
echo "========================================"
echo
echo "To start the application:"
echo "1. Start MySQL server"
echo "2. Run: python start_application.py"
echo
echo "Or start manually:"
echo "- Backend: cd Backend && source venv/bin/activate && uvicorn app.main:app --reload"
echo "- Frontend: cd Frontend && npm run dev"
echo 