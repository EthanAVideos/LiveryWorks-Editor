# LiveryWorks Editor SDK v1.0.0

Official development kit for creating addons for LiveryWorks Editor.

## Quick Start

1. Create a folder in `addons/` with your addon name
2. Create `data.json` with your addon metadata
3. Create `addon.py` using the SDK
4. Restart the editor

## Folder Structure
addons/
├── data.json # Addon metadata (enabled, author, version, etc.)
└─YourAddonName/
    └── addon.py # Your addon code


## data.json Template

```json
{
  "YourAddonName": {
    "enabled": "true",
    "author": "Your Name",
    "version": "1.0.0",
    "description": "What your addon does",
    "addonFile": "YourAddonName/addon.py"
  }
}

```

## Lifecycle Methods

The editor automatically calls these methods if they exist in your addon:

Method                                  When Called                 Purpose
1. on_editor_start(editor)	                Editor starts up            Initialize your addon
2. on_ui_ready(editor)	                    UI fully loaded	            Add menus, buttons, panels
3. add_welcome_instructions(dialog)        Welcome dialog shown        Add instructions to welcome screen

The editor parameter is the main editor window instance. You should always call sdk.init(editor) at the start of these methods.

## API Regerence

**Editor Access**
sdk.editor       # Main editor window (ModelViewer instance)
sdk.gl_widget    # 3D viewport widget
sdk.model        # Current model data (vertices, faces, UVs, etc.)
sdk.logos        # List of loaded Logo objects

**Model API**
# Load a 3D model
sdk.load_model("/path/to/model.obj", "/path/to/texture.png")

# Get information about the current model
info = sdk.get_model_info()
# Returns dict: {
#     "path": "/path/to/model.obj",
#     "vertices": 14222,
#     "faces": 14755,
#     "scale": 6.58,
#     "texture": "/path/to/texture.png"
# }
# Returns None if no model is loaded

**Logo API**
# Add a logo with default position and size
logo = sdk.add_logo("/path/to/logo.png")

# Add a logo with custom position and size
logo = sdk.add_logo(
    "/path/to/logo.png",
    position=[0.0, 0.5, 0.0],  # X, Y, Z in world units
    width=0.3,                   # Width in world units
    height=0.3                   # Height in world units
)

# Remove a logo
sdk.remove_logo(logo)

# Get the currently selected logo
selected = sdk.get_selected_logo()
# Returns Logo object or None

**UI API**
# Add a menu to the menu bar
menu = sdk.add_menu("My Addon Menu")
action = menu.addAction("My Action")
action.triggered.connect(my_callback_function)

# Add a button to the main toolbar
sdk.add_toolbar_action(
    icon=None,           # QIcon or None
    text="Button Text",  # Display text
    tooltip="Tooltip",   # Hover tooltip
    callback=my_function # Function to call when clicked
)

# Show a message in the status bar
sdk.show_status("Processing...", timeout=3000)  # timeout in milliseconds

# Show a message dialog
sdk.show_dialog("Title", "Message")                    # Information dialog
sdk.show_dialog("Title", "Warning!", "warning")        # Warning dialog
sdk.show_dialog("Title", "Error!", "error")            # Error dialog

**Logging API**
sdk.log("Something happened")              # Info level
sdk.log("Debug information", "debug")      # Debug level (only in log file)
sdk.log("Warning message", "warning")      # Warning level
sdk.log("Error occurred!", "error")        # Error level

**Logs appear in the console, the in-editor console panel, and the log files in the logs/ folder.**

**Utility API**
# Get the file path to your addon's folder
path = sdk.get_addon_path("YourAddonName")
# Example: "/path/to/editor/addons/YourAddonName"

# Register a global keyboard shortcut
shortcut = sdk.register_hotkey("Ctrl+Shift+H", my_callback)
# Shortcut works anywhere in the editor


**Full working addon example in examples/ that demonstrates menus, toolbar buttons, dialogs, and model info.**
