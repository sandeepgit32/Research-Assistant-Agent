#!/usr/bin/env python3
"""
Research Assistant Main Entry Point

This is the main entry point for the Research Assistant application.
It launches the Gradio web interface.
"""

import os
import sys


def main():
    """Main function to launch the Research Assistant interface."""
    # Add the project root to Python path
    project_root = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, project_root)

    # Import after path setup
    from src.ui.app import create_interface

    interface = create_interface()
    interface.launch(server_name="0.0.0.0", server_port=7860, inbrowser=True)


if __name__ == "__main__":
    main()
