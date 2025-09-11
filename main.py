#!/usr/bin/env python3
"""
Scoliosis Detection System
Main entry point for the application
"""

import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Main entry point for the Scoliosis Detection System"""
    try:
        print("Starting Scoliosis Detection System...")
        print("Opening login screen...")

        # Start with the login screen first
        import src.auth.login

    except ImportError as e:
        print(f"Error importing login module: {e}")
        print("Please ensure all dependencies are installed.")
        print("Run: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
