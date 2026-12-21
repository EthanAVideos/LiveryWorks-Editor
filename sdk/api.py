"""
Main SDK API class
Provides a clean interface for addons to interact with the editor
"""

from PyQt5.QtWidgets import QMessageBox

class LiverySDK:
    """Main SDK singleton that wraps editor functionality"""

    def __init__(self):
        self._editor = None
        self._initialized = False

    def init(self, editor):
        """Initialize SDK with editor instance (called by editor)"""
        self._editor = editor
        self._initialized = True

    # ---- Editor Access ----
    @property
    def editor(self):
        return self._editor

    @property
    def gl_widget(self):
        return self._editor.gl_widget if self._editor else None

    @property
    def model(self):
        """Get current model data"""
        return self.gl_widget.model_data if self.gl_widget else None

    @property
    def logos(self):
        """Get list of loaded logos"""
        return self.gl_widget.logos if self.gl_widget else []

    # ---- UI Helpers ----
    def add_menu(self, menu_name):
        """Add a menu to the menubar"""
        if self._editor:
            return self._editor.menuBar().addMenu(menu_name)
        return None

    def add_toolbar_action(self, icon, text, tooltip, callback):
        """Add a button to the main toolbar"""
        for tb in self._editor.findChildren(QToolBar):
            if "Main Toolbar" in tb.windowTitle():
                action = QAction(icon, text, self._editor)
                action.setToolTip(tooltip)
                action.triggered.connect(callback)
                tb.addAction(action)
                return action
        return None

    def show_status(self, message, timeout=3000):
        """Show message in status bar"""
        if self._editor:
            self._editor.statusBar.showMessage(message, timeout)

    def show_dialog(self, title, message, level="info"):
        """Show a message dialog"""
        if level == "error":
            QMessageBox.critical(self._editor, title, message)
        elif level == "warning":
            QMessageBox.warning(self._editor, title, message)
        else:
            QMessageBox.information(self._editor, title, message)

    # ---- Model API ----
    def load_model(self, filepath, texture_path=None):
        """Load a 3D model"""
        if self.gl_widget:
            return self.gl_widget.load_model(filepath, texture_path)
        return False

    def get_model_info(self):
        """Get current model information"""
        if not self.model:
            return None
        return {
            "path": self.model.model_path,
            "vertices": len(self.model.vertices),
            "faces": len(self.model.faces),
            "scale": self.model.model_scale,
            "texture": self.model.texture_path,
        }

    # ---- Logo API ----
    def add_logo(self, image_path, position=None, width=None, height=None):
        """Add a logo to the model"""
        if not self.gl_widget or not self.model:
            return None

        from editor import Logo

        if position is None:
            position = self.model.center.tolist()
        if width is None:
            width = self.model.model_scale * 0.1
        if height is None:
            height = self.model.model_scale * 0.1

        logo = Logo(image_path, position=position, width=width, height=height)
        logo.texture_id = logo.load_texture()
        logo.uv_position = self.model.get_uv_from_3d_point(position)

        self.logos.append(logo)

        # Update tree
        item = QTreeWidgetItem([os.path.basename(image_path)])
        item.setData(0, Qt.UserRole, len(self.logos) - 1)
        self._editor.logo_tree.addTopLevelItem(item)

        self.gl_widget.update()
        return logo

    def remove_logo(self, logo):
        """Remove a logo"""
        if logo in self.logos:
            idx = self.logos.index(logo)
            self.logos.remove(logo)
            self._editor.logo_tree.takeTopLevelItem(idx)
            self.gl_widget.update()
            return True
        return False

    def get_selected_logo(self):
        """Get currently selected logo"""
        return self.gl_widget.selected_logo if self.gl_widget else None

    # ---- Logging ----
    def log(self, message, level="info"):
        """Log a message to the editor's log system"""
        from editor import log as editor_log
        if level == "debug":
            editor_log.debug(f"[SDK] {message}")
        elif level == "warning":
            editor_log.warning(f"[SDK] {message}")
        elif level == "error":
            editor_log.error(f"[SDK] {message}")
        else:
            editor_log.info(f"[SDK] {message}")

    # ---- Utility ----
    def get_addon_path(self, addon_name):
        """Get the path to an addon's directory"""
        addons_dir = os.path.join(self._editor.app_path, "addons")
        return os.path.join(addons_dir, addon_name)

    def register_hotkey(self, key_sequence, callback):
        """Register a global keyboard shortcut"""
        shortcut = QShortcut(QKeySequence(key_sequence), self._editor)
        shortcut.activated.connect(callback)
        return shortcut

# Global instance
sdk = LiverySDK()
