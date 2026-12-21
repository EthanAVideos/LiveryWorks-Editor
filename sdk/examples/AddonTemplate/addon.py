"""
Example Addon - Demonstrates SDK usage
"""

from sdk import sdk

ADDON_NAME = "Example"
ADDON_VERSION = "1.0.0"

def on_editor_start(editor):
    """Called when editor starts"""
    sdk.init(editor)
    sdk.log(f"{ADDON_NAME} v{ADDON_VERSION} loaded!")

def on_ui_ready(editor):
    """Called when UI is ready - add UI elements"""
    sdk.init(editor)

    # Add a menu with multiple items
    menu = sdk.add_menu("Example Addon")

    say_hello_action = menu.addAction("Say Hello")
    say_hello_action.triggered.connect(
        lambda: sdk.show_dialog("Hello!", "Hello from Example Addon!")
    )

    model_info_action = menu.addAction("Show Model Info")
    model_info_action.triggered.connect(show_model_info)

    menu.addSeparator()

    about_action = menu.addAction("About")
    about_action.triggered.connect(
        lambda: sdk.show_dialog(
            "About Example Addon",
            f"Example Addon v{ADDON_VERSION}\n\nA demonstration addon for LiveryWorks Editor."
        )
    )

    # Add a toolbar button
    sdk.add_toolbar_action(
        None,
        "Example",
        "Click for model info",
        show_model_info
    )

    # Register a keyboard shortcut
    sdk.register_hotkey("Ctrl+Shift+E",
        lambda: sdk.show_status("Shortcut pressed!")
    )

def show_model_info():
    """Display information about the currently loaded model"""
    info = sdk.get_model_info()
    if info:
        message = (
            f"Model: {info['path']}\n"
            f"Vertices: {info['vertices']:,}\n"
            f"Faces: {info['faces']:,}\n"
            f"Scale: {info['scale']:.2f}\n"
            f"Texture: {info['texture']}"
        )
        sdk.show_dialog("Model Information", message)
    else:
        sdk.show_dialog(
            "No Model Loaded",
            "Please load a 3D model first using File → Load Model.",
            "warning"
        )

def add_welcome_instructions(dialog):
    """Add instructions to the welcome dialog"""
    dialog.add_instructions("""
    <h3>Example Addon:</h3>
    <ul>
        <li>Check the <b>Example Addon</b> menu for options</li>
        <li>Click the <b>Example</b> toolbar button for model info</li>
        <li>Press <b>Ctrl+Shift+E</b> to test the shortcut</li>
    </ul>
    """)
