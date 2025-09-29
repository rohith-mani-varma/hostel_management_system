#!/usr/bin/env python3
"""
CampusResidence Pro - Main Entry Point
Advanced Student Accommodation Management System

This is the main entry point for the CampusResidence Pro application.
Run this file to start the Streamlit web application.

Usage:
    python run_campus_residence.py
    or
    streamlit run run_campus_residence.py

Author: CampusResidence Pro Development Team
Version: 2.0
License: MIT
"""

import sys
import os
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'streamlit',
        'pandas', 
        'mysql.connector',
        'numpy'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\nInstall missing packages with:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def check_database_connection():
    """Check if database connection is available"""
    try:
        from residence_database import mydb
        if mydb.is_connected():
            print("Database connection successful")
            return True
        else:
            print("Database connection failed")
            return False
    except Exception as e:
        print(f"Database connection error: {e}")
        print("Make sure MySQL is running and database 'campus_residence_pro' exists")
        return False

def main():
    """Main entry point"""
    print("CampusResidence Pro - Starting Application")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('campus_residence_app.py'):
        print("Error: campus_residence_app.py not found")
        print("Make sure you're running this from the project directory")
        sys.exit(1)
    
    # Check dependencies
    print("Checking dependencies...")
    if not check_dependencies():
        sys.exit(1)
    
    # Check database connection
    print("Checking database connection...")
    if not check_database_connection():
        print("Warning: Database connection failed, but continuing...")
        print("You can still run the app, but database features may not work")
    
    print("All checks passed!")
    print("Starting CampusResidence Pro...")
    print("=" * 50)
    
    # Start the Streamlit app
    try:
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 
            'campus_residence_app.py',
            '--server.port', '8501',
            '--server.address', 'localhost',
            '--browser.gatherUsageStats', 'false'
        ])
    except KeyboardInterrupt:
        print("\nCampusResidence Pro stopped by user")
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
