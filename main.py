"""
PDF to Audiobook Converter
Main entry point for the application.

Usage:
    python main.py
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.app import run_app


def main():
    """Main entry point."""
    print("=" * 50)
    print("  PDF to Audiobook Converter")
    print("=" * 50)
    print("\nStarting application...")
    
    try:
        run_app()
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
