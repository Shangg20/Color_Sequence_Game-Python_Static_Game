from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QVBoxLayout, QFrame, QHBoxLayout, QPushButton, QDialog, QLabel, QMessageBox
from PyQt5.QtCore import Qt, QTimer
import sys
import pause_rc
import gameplay_rc
import game_over_rc
import importlib
import random

class GameplayScreen(QFrame):
    def __init__(self):
        super().__init__()
        try:
            uic.loadUi("C:/Workspace/PyStat_Game/ui/gameplay.ui", self)
            print("Gameplay UI loaded successfully.")
        except Exception as e:
            print(f"Error loading gameplay.ui: {e}")
        self.setWindowTitle("Gameplay")
        self.setWindowFlags(Qt.Window)
        self.center_window()
    
        self.home_button = self.findChild(QPushButton, "HOME_button")
        if self.home_button:
            self.home_button.clicked.connect(self.home_window)

        self.pause_button = self.findChild(QPushButton, "PAUSE_button")
        if self.pause_button:
            self.pause_button.clicked.connect(self.pause_window)
        
        self.sequence = []  # The sequence of colors
        self.player_input = []  # The player's input
        self.colors = ["red", "yellow", "blue", "green"]  # Available colors
        self.color_buttons = {
            "red": self.findChild(QPushButton, "red_button"),
            "yellow": self.findChild(QPushButton, "yellow_button"),
            "blue": self.findChild(QPushButton, "blue_button"),
            "green": self.findChild(QPushButton, "green_button"),
        }

        for color, button in self.color_buttons.items():
            if button is None:
                print(f"Error: Button for clor {color} not found.")
            else:
                print(f"Button for color {color} found.")
        # Score variables
        self.current_score = 0
        self.highest_score = 0

        # Connect buttons to player input
        self.color_buttons["red"].clicked.connect(lambda: self.handle_player_input("red"))
        self.color_buttons["yellow"].clicked.connect(lambda: self.handle_player_input("yellow"))
        self.color_buttons["blue"].clicked.connect(lambda: self.handle_player_input("blue"))
        self.color_buttons["green"].clicked.connect(lambda: self.handle_player_input("green"))

        # Start the game
        self.start_game()

    def start_game(self):
        """Initialize the game."""
        self.sequence = []
        self.player_input = []
        self.current_score = 0  # Reset current score
        self.update_score_labels()  # Update the score labels
        self.add_to_sequence()
        self.play_sequence()

    def add_to_sequence(self):
        self.sequence.append(random.choice(self.colors))

    def play_sequence(self):
        self.player_input = []  # Reset player input
        self.current_index = 0  # Index for the sequence
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.light_up_next_button)
        self.timer.start(1000)

        QTimer.singleShot(len(self.sequence) * 1000 + 800, self.notify_user_turn)

    def notify_user_turn(self):
        message_box = CustomMessageBox(self)
        message_box.exec_()

    def light_up_next_button(self):
        if self.current_index < len(self.sequence):
            color = self.sequence[self.current_index]
            button = self.color_buttons[color]
            original_color = button.styleSheet()

            glow_styles = {
                "red": "background-color: rgba(255, 0, 0, 0.8); border: 4px solid rgba(255, 0, 0, 0.8); border-radius: 30px;",
                "yellow": "background-color: rgba(255, 255, 0, 0.8); border: 4px solid rgba(255, 255, 0, 0.8); border-radius: 30px;",
                "blue": "background-color: rgba(0, 0, 255, 0.8); border: 4px solid rgba(0, 0, 255, 0.8); border-radius: 30px;",
                "green": "background-color: rgba(0, 255, 0, 0.8); border: 4px solid rgba(0, 255, 0, 0.8); border-radius: 30px;",
            }

            button.setStyleSheet(glow_styles[color])
            QTimer.singleShot(500, lambda: button.setStyleSheet(original_color))  # Reset after 500ms
            self.current_index += 1
        else:
            self.timer.stop() 
            
    def handle_player_input(self, color):
        button = self.color_buttons[color]
        original_color = button.styleSheet()
        button.setStyleSheet("background-color: rgba(255,255,255,0.9); border: 4px solid black; border-radius: 30px;")  # Highlight button
        QTimer.singleShot(200, lambda: button.setStyleSheet(original_color))
        self.player_input.append(color)
        if self.player_input == self.sequence[:len(self.player_input)]:
            if len(self.player_input) == len(self.sequence):
                # Player completed the sequence
                self.current_score += 1
                if self.current_score > self.highest_score:
                    self.highest_score = self.current_score
                self.update_score_labels()
                self.add_to_sequence()
                self.play_sequence()
        else:
            # Player made a mistake
            self.game_over()

    def update_score_labels(self):
        """Update the Current Score and Highest Score labels."""
        print(f"Updating labels: Current Score = {self.current_score}, Highest Score = {self.highest_score}")
        current_score_label = self.findChild(QLabel, "currscore_label")
        highest_score_label = self.findChild(QLabel, "highscore_label")
        if current_score_label:
            current_score_label.setText(f"Current Score: {self.current_score}")
        else:
            print("Error: Current score label not found")

        if highest_score_label:
            highest_score_label.setText(f"Highest Score: {self.highest_score}")
        else:
            print("Error: Highest Score label not found.")

    def game_over(self):
        print("Opening the game over ui....")
        self.timer.stop()
        self.game_over_dialog = GameOverWindow(self)
        self.game_over_dialog.update_scores(self.current_score, self.highest_score)
        self.game_over_dialog.center_window()
        self.game_over_dialog.exec_()

    def home_window(self):
        self.hide()
        game_menu_module = importlib.import_module("ColorSequenceGame")
        GameMenu = getattr(game_menu_module, "GameMenu")
        self.game_menu = GameMenu()
        self.game_menu.show()

    def pause_window(self):
        self.timer.stop()
        print("opening the pause")
        self.pause_dialog = PauseWindow(self)
        self.pause_dialog.exec_()

    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())

class CustomMessageBox(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.FramelessWindowHint)  # Make the window frameless
        self.setStyleSheet("background-color: #14b9ff; border: 2px solid #ffffff; border-radius: 10px; border: none;")

        # Create the custom title bar
        self.title_bar = QHBoxLayout()
        self.title_label = QLabel("Your Turn!")
        self.title_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #14b9ff; border: none;")
        self.close_button = QPushButton("X")
        self.close_button.setStyleSheet("""
            QPushButton {
                background-color: #ff5c5c;
                color: white;
                border: none;
                font-size: 14px;
                font-weight: bold;
                padding: 5px 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #ff7878;
            }
            QPushButton:pressed {
                background-color: #ff4040;
            }
        """)
        self.close_button.clicked.connect(self.close)

        self.title_bar.addWidget(self.title_label)
        self.title_bar.addStretch()
        self.title_bar.addWidget(self.close_button)

        # Create the content area
        self.content_label = QLabel(
            """
            <p style='text-align: center;'>
                <span style='font-size: 24px; font-weight: bold; color: #333333;'>Your Turn!</span>
            </p>
            <p style='text-align: center;'>
                Now it's your turn to click the sequence!
            </p>
            """
        )
        self.content_label.setStyleSheet("color: #002060; font-size: 16px;")

        # Create the OK button
        self.ok_button = QPushButton("OK")
        self.ok_button.setStyleSheet("""
            QPushButton {
                background-color: #4682b4;
                color: white;
                border: none;
                font-size: 16px;
                font-weight: bold;
                padding: 8px 16px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #5a9bd3;
            }
            QPushButton:pressed {
                background-color: #3a6f92;
            }
        """)
        self.ok_button.clicked.connect(self.accept)

        # Layout for the content and buttons
        self.layout = QVBoxLayout()
        self.layout.addLayout(self.title_bar)
        self.layout.addWidget(self.content_label)
        self.layout.addWidget(self.ok_button, alignment=Qt.AlignCenter)
        self.setLayout(self.layout)

        # Set the size of the dialog
        self.setFixedSize(400, 200)

        self.adjust_position()

    def adjust_position(self):
        """Center the dialog and adjust slightly to the left."""
        self.adjustSize()
        if self.parent():
            # Use parent's geometry to calculate position
            parent_geom = self.parent().geometry()
            parent_center = parent_geom.center()
            self.move(parent_center.x() - self.width() // 2 - 90,  # Adjust 20 pixels to the left
                      parent_center.y() - self.height() // 2)
        else:
            # Fallback: center on screen
            screen_geom = QApplication.primaryScreen().availableGeometry()
            center_x = (screen_geom.width() - self.width()) // 2 - 90  # Adjust 20 pixels to the left
            center_y = (screen_geom.height() - self.height()) // 2
            self.move(center_x, center_y)


class GameOverWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        try:
            uic.loadUi("C:/Workspace/PyStat_Game/ui/game_over.ui", self)
            print("Game Over UI loaded successfully.")
        except Exception as e:
            print(f"Error loading game_over.ui: {e}")
        self.setWindowTitle("Game Over")
        self.setWindowFlags(Qt.FramelessWindowHint)


        self.retry_button = self.findChild(QPushButton, "retry_button")
        if self.retry_button:
            self.retry_button.clicked.connect(self.retry_game)

        self.exit_button = self.findChild(QPushButton, "exit_button")
        if self.exit_button:
            self.exit_button.clicked.connect(self.exit_game)

        self.center_window()

    def update_scores(self, current_score, highest_score):
        """Update the score labels in the Game Over window."""
        current_score_label = self.findChild(QLabel, "currscore_label")
        highest_score_label = self.findChild(QLabel, "highscore_label")
        if current_score_label:
            current_score_label.setText(f"Score: {current_score}")
            print(f"Current Score label updated: {current_score}")
        else:
            print("Error: Current score label not found.")
        if highest_score_label:
            highest_score_label.setText(f"Highest Score: {highest_score}")
            print(f"Highest Score label updated: {highest_score}")
        else:
            print("Error: Highest score label not found.")

    def retry_game(self):
        self.close()
        if self.parent():
            self.parent().start_game()

    def exit_game(self):
        self.close()
        if self.parent():
            self.parent().home_window()

        game_menu_module = importlib.import_module("ColorSequenceGame")
        GameMenu = getattr(game_menu_module, "GameMenu")
        self.game_menu = GameMenu()
        self.game_menu.show()
    
    def center_window(self):
        self.adjustSize()
        if self.parent():
            # Use parent's geometry instead of frameGeometry to avoid offset
            parent_geom = self.parent().geometry()
            parent_center = parent_geom.center()
            self.move(parent_center.x() - self.width() // 2 - 90, parent_center.y() - self.height() // 2)
        else:
            # Fallback: center on screen
            screen_geom = QApplication.primaryScreen().availableGeometry()
            center_x = (screen_geom.width() - self.width()) // 2 - 90
            center_y = (screen_geom.height() - self.height()) // 2
            self.move(center_x, center_y)


class PauseWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        try:
            uic.loadUi("C:/Workspace/PyStat_Game/ui/pause.ui", self)
            print("Pause UI loaded successfully.")
        except Exception as e:
            print(f"Error loading pause.ui: {e}")
        self.setWindowFlags(Qt.FramelessWindowHint)


        self.resume_button = self.findChild(QPushButton, "resume_button")
        if self.resume_button:
            self.resume_button.clicked.connect(self.resume_game)

        self.restart_button = self.findChild(QPushButton, "restart_button")
        if self.resume_button:
            self.restart_button.clicked.connect(self.restart_game)

        self.exit_button = self.findChild(QPushButton, "exit_button")
        if self.exit_button:
            self.exit_button.clicked.connect(self.close_window)

        self.center_window()

    def center_window(self):
        self.adjustSize()
        if self.parent():
            # Use parent's geometry instead of frameGeometry to avoid offset
            parent_geom = self.parent().geometry()
            parent_center = parent_geom.center()
            self.move(parent_center.x() - self.width() // 2 - 90, parent_center.y() - self.height() // 2)
        else:
            # Fallback: center on screen
            screen_geom = QApplication.primaryScreen().availableGeometry()
            center_x = (screen_geom.width() - self.width()) // 2 - 90
            center_y = (screen_geom.height() - self.height()) // 2
            self.move(center_x, center_y)

    def resume_game(self):
        self.close()
        if self.parent():
            self.parent().timer.stop()

    def restart_game(self):
        self.close()
        if self.parent():
            self.parent().start_game()

    def close_window(self):
        self.close()
        if self.parent():
            self.parent().close()
        
        game_menu_module = importlib.import_module("ColorSequenceGame")
        GameMenu = getattr(game_menu_module, "GameMenu")
        self.game_menu = GameMenu()
        self.game_menu.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    gameplay_screen = GameplayScreen()
    gameplay_screen.show()
    sys.exit(app.exec_())
