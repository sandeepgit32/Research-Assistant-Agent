"""
This is the main entry point for the Research Assistant application.
It launches the Gradio web interface.
"""


def main():
    """Main function to launch the Research Assistant interface."""
    # Import after path setup
    from src.ui.app import create_interface

    interface = create_interface()
    # In Gradio, inbrowser=True tells Gradio to automatically open the app in
    # your default web browser when the server starts.
    interface.launch(server_name="0.0.0.0", server_port=7860, inbrowser=True)


if __name__ == "__main__":
    main()
