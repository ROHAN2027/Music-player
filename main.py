#!/usr/bin/env python3
"""
MPlayer - Terminal-based Media Player
A mini media shell for searching, downloading, and playing audio/video from YouTube
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cli import MPlayerCLI
from utils import ensure_directories, print_error


def main():
    """Main entry point for mplayer application"""
    try:
        # Ensure required directories exist
        ensure_directories()
        
        # Create and run CLI
        cli = MPlayerCLI()
        cli.run()
        
    except KeyboardInterrupt:
        print("\n")
        print_error("Application interrupted by user")
        sys.exit(0)
    
    except Exception as e:
        print_error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
