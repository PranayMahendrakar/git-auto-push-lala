#!/usr/bin/env python3
"""
Git Auto Push Lala - Main Entry Point
A professional Git repository manager for GitHub.

Usage:
    python main.py
    
Or run directly:
    python -m git_auto_push_lala
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app import main

if __name__ == "__main__":
    main()
