#!/usr/bin/env python3
"""
Startup script for FuelBlend AI application
This script starts both the backend and frontend servers.
"""

import subprocess
import sys
import os
import time
import signal
import threading
from pathlib import Path

def run_backend():
    """Start the FastAPI backend server"""
    print("🚀 Starting Backend Server...")
    backend_dir = Path("Backend")
    os.chdir(backend_dir)
    
    try:
        # Activate virtual environment and start uvicorn
        if sys.platform == "win32":
            subprocess.run([
                "venv\\Scripts\\activate.bat", "&&",
                "uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"
            ], shell=True, check=True)
        else:
            subprocess.run([
                "source", "venv/bin/activate", "&&",
                "uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"
            ], shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Backend server failed to start: {e}")
    except KeyboardInterrupt:
        print("🛑 Backend server stopped")

def run_frontend():
    """Start the Next.js frontend server"""
    print("🚀 Starting Frontend Server...")
    frontend_dir = Path("Frontend")
    os.chdir(frontend_dir)
    
    try:
        subprocess.run(["npm", "run", "dev"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Frontend server failed to start: {e}")
    except KeyboardInterrupt:
        print("🛑 Frontend server stopped")

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    # Check if Node.js is installed
    try:
        subprocess.run(["node", "--version"], check=True, capture_output=True)
        print("✅ Node.js is installed")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Node.js is not installed. Please install Node.js v18 or higher.")
        return False
    
    # Check if Python is installed
    try:
        subprocess.run([sys.executable, "--version"], check=True, capture_output=True)
        print("✅ Python is installed")
    except subprocess.CalledProcessError:
        print("❌ Python is not installed. Please install Python v3.8 or higher.")
        return False
    
    # Check if MySQL is running (optional check)
    try:
        import mysql.connector
        print("✅ MySQL connector is available")
    except ImportError:
        print("⚠️  MySQL connector not found. Backend may not work properly.")
    
    return True

def main():
    """Main function to start the application"""
    print("🎯 FuelBlend AI - Full-Stack Application")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Dependencies check failed. Please install required software.")
        sys.exit(1)
    
    print("\n📋 Prerequisites:")
    print("1. Make sure MySQL server is running")
    print("2. Ensure you've run the database setup script")
    print("3. Check that environment files are configured")
    print("\n🚀 Starting servers...\n")
    
    # Start backend in a separate thread
    backend_thread = threading.Thread(target=run_backend, daemon=True)
    backend_thread.start()
    
    # Wait a moment for backend to start
    time.sleep(3)
    
    # Start frontend
    run_frontend()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
        sys.exit(0) 