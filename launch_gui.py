#!/usr/bin/env python3
"""
GUI Launcher for Scoliosis Detection System
This script properly launches the main GUI with correct imports
"""

import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def launch_gui(username=None):
    """Launch the main GUI application"""
    try:
        # Set command line argument if username provided
        if username:
            sys.argv = ['GUI_Basic.py', username]
        
        # Import and run the main GUI application
        import src.gui.GUI_Basic
        
    except Exception as e:
        print(f"Error launching GUI: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    # Get username from command line if provided
    username = sys.argv[1] if len(sys.argv) > 1 else None
    launch_gui(username)
