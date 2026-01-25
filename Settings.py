from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QFrame, QPushButton
from PyQt5.QtCore import Qt
import sys
import settings_rc
import importlib

class Settings(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        try:
            uic.loadUi("C:/Workspace/PyStat_Game/ui/settings.ui", self)
            print("Gameplay UI loaded successfully.")
        except Exception as e:
            print(f"Error loading gameplay.ui: {e}")
        self.setWindowTitle("Settings")
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.center_window()

        self.close_button = self.findChild(QPushButton, "close_button")
        if self.close_button:
            self.close_button.clicked.connect(self.close_window)

    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())

    def close_window(self):
        self.hide()
        game_menu_module = importlib.import_module("ColorSequenceGame")
        GameMenu = getattr(game_menu_module, "GameMenu")
        self.game_menu = GameMenu()
        self.game_menu.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    settings_screen = Settings()
    settings_screen.show()
    sys.exit(app.exec_())
