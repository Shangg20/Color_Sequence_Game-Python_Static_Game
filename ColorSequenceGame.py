from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QFrame, QSlider, QStackedWidget, QVBoxLayout, QHBoxLayout, QDesktopWidget, QMainWindow, QPushButton, QLabel, QDialog
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QMovie  
import sys
import random
import pygame
import progress_bar
import main_menu_bg_rc
import mechanics_rc
import pause_rc
import gameplay_rc
import game_over_rc
import settings_rc

class MainWindow(QFrame):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Color Sequence Game")
        self.setGeometry(0, 0, 1200, 750)
        self.setWindowFlags(Qt.FramelessWindowHint)  # Optional: Make the window frameless
        self.center_window()
        # Create a QStackedWidget to manage screens
        self.stacked_widget = QStackedWidget(self)
        self.stacked_widget.setGeometry(0, 0, 1200, 750)

        # Add screens to the QStackedWidget
        self.splash_screen = SplashScreen(self)
        self.game_menu = GameMenu(self)
        self.gameplay_screen = GameplayScreen(self)
        self.settings_screen = Settings(self)
        self.mechanics_screen = Mechanics(self)

        self.stacked_widget.addWidget(self.splash_screen)
        self.stacked_widget.addWidget(self.game_menu)
        self.stacked_widget.addWidget(self.gameplay_screen)
        self.stacked_widget.addWidget(self.settings_screen)
        self.stacked_widget.addWidget(self.mechanics_screen)

        # Start with the splash screen
        self.stacked_widget.setCurrentWidget(self.splash_screen)

        # Connect splash screen to transition to the game menu
        self.splash_screen.finished.connect(self.show_game_menu)

        self.sfx_sounds = []
        self.collect_sfx_sounds()
    
    def center_window(self):
        """Center the MainWindow on the screen."""
        screen_geometry = QApplication.primaryScreen().availableGeometry()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_geometry.center())
        self.move(window_geometry.topLeft())

    def show_game_menu(self):
        """Switch to the GameMenu."""
        self.stacked_widget.setCurrentWidget(self.game_menu)

        if not pygame.mixer.get_init():  # Initialize the mixer if not already initialized
            pygame.mixer.init()

        if not pygame.mixer.music.get_busy():  # Check if music is already playing
            pygame.mixer.music.load("C:/Workspace/PyStat_Game/trial(funny).mp3")
            pygame.mixer.music.play(-1)  # Loop indefinitely
            pygame.mixer.music.set_volume(0.1)

    def show_gameplay_screen(self):
        """Switch to the GameplayScreen."""
        self.stacked_widget.setCurrentWidget(self.gameplay_screen)

    def show_settings_screen(self):
        """Switch to the Settings screen."""
        self.stacked_widget.setCurrentWidget(self.settings_screen)

    def show_mechanics_screen(self):
        """Switch to the Mechanics screen."""
        self.stacked_widget.setCurrentWidget(self.mechanics_screen)

    def collect_sfx_sounds(self):
        self.sfx_sounds = []
        self.sfx_sounds.append(self.game_menu.buttons_sfx)
        self.sfx_sounds.append(self.gameplay_screen.buttons_sfx)        
        self.sfx_sounds.append(self.gameplay_screen.gameover_sfx)
        self.sfx_sounds.append(self.gameplay_screen.user_turn_sfx)
        self.sfx_sounds.append(self.gameplay_screen.button_sequence_sfx)
        self.sfx_sounds.append(self.settings_screen.buttons_sfx)
        self.sfx_sounds.append(self.mechanics_screen.buttons_sfx)

    def set_sfx_volume(self, volume):
        for sfx in self.sfx_sounds:
            sfx.set_volume(volume)  

class SplashScreen(QFrame):
    finished = pyqtSignal() 
    def __init__(self, parent=None):
        super().__init__(parent)
        # Load the splash screen UI
        uic.loadUi("C:/Workspace/PyStat_Game/ui/splash_screen.ui", self)
        self.center_window()
        self.setWindowFlags(Qt.FramelessWindowHint)


        self.loading_label = self.findChild(QFrame, "loading_label")
        if self.loading_label:
            self.setup_loader()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.close_splash_screen)
        self.timer.start(3000)
        
    
    def setup_loader(self):
        movie = QMovie("C:/Workspace/PyStat_Game/ui/loading-4.gif")
        self.loading_label.setMovie(movie)
        self.loading_label.setAlignment(Qt.AlignCenter) 
        movie.start()

    def close_splash_screen(self):
        self.timer.stop()
        self.finished.emit()

    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())

class GameMenu(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi("C:/Workspace/PyStat_Game/ui/game_menu.ui", self)
        self.controller = controller
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setup_buttons()
        self.center_window()

        # Initialize pygame.mixer if not already initialized
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        self.buttons_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/pop_up.mp3")

    def setup_buttons(self):
        self.start_button = self.findChild(QPushButton, "play_button")
        if self.start_button:
            self.start_button.clicked.connect(self.start_game)
        
        self.exit_button = self.findChild(QPushButton, "exit_button")
        if self.exit_button:
            self.exit_button.clicked.connect(self.close_game)

        self.settings_button = self.findChild(QPushButton, "settings_button")
        if self.settings_button:
            self.settings_button.clicked.connect(self.open_settings)
    
        self.mechanics_button = self.findChild(QPushButton, "mechanics_button")
        if self.mechanics_button:
            self.mechanics_button.clicked.connect(self.open_mechanics)

    def start_game(self):
        self.buttons_sfx.play()
        """Switch to the GameplayScreen."""
        self.controller.show_gameplay_screen()

    def close_game(self):
        self.buttons_sfx.play()
        QApplication.instance().quit()

    def open_settings(self):
        self.buttons_sfx.play()
        """Switch to the Settings screen."""
        self.controller.show_settings_screen()

    def open_mechanics(self):
        self.buttons_sfx.play( )
        """Switch to the Mechanics screen."""
        self.controller.show_mechanics_screen()

    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())


  # Start background musi

class GameplayScreen(QFrame):
    def __init__(self, controller):
        super().__init__()
        try:
            uic.loadUi("C:/Workspace/PyStat_Game/ui/gameplay.ui", self)
            print("Gameplay UI loaded successfully.")
        except Exception as e:
            print(f"Error loading Gameplay UI: {e}")
        self.controller = controller
        self.setWindowFlags(Qt.Window)
        self.center_window()

        self.home_button = self.findChild(QPushButton, "HOME_button")
        if self.home_button:
            self.home_button.clicked.connect(self.home_window)

        self.pause_button = self.findChild(QPushButton, "PAUSE_button")
        if self.pause_button:
            self.pause_button.clicked.connect(self.pause_window)

        self.sequence = []
        self.player_input = []
        self.colors = ["red", "yellow", "blue", "green"]
        self.color_buttons = {
            "red": self.findChild(QPushButton, "red_button"),
            "yellow": self.findChild(QPushButton, "yellow_button"),
            "blue": self.findChild(QPushButton, "blue_button"),
            "green": self.findChild(QPushButton, "green_button"),
        }

        for color, button in self.color_buttons.items():
            if button is None:
                print(f"Error: Button for color {color} not found.")
            else:
                print(f"Button for color {color} found.")
        # Score variables
        self.current_score = 0
        self.highest_score = 0
        
        # Initialize pygame.mixer if not already initialized
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        
        # Load the sound effect
        self.user_turn_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/coins_buttons_sfx.mp3")
        self.gameover_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/game_over_sound.wav")
        self.button_sequence_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/coin_sound.mp3")
        self.buttons_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/pop_up.mp3")

        # Connect buttons to player input
        self.color_buttons["red"].clicked.connect(lambda: self.handle_player_input("red"))
        self.color_buttons["yellow"].clicked.connect(lambda: self.handle_player_input("yellow"))
        self.color_buttons["blue"].clicked.connect(lambda: self.handle_player_input("blue"))
        self.color_buttons["green"].clicked.connect(lambda: self.handle_player_input("green"))

    def showEvent(self, event):
        """Start the game when the GameplayScreen is shown."""
        super().showEvent(event)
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

        for button in self.color_buttons.values():
            button.setEnabled(False)

    def notify_user_turn(self):
        self.pause_button.setEnabled(False)
        
        self.notify_dialog = CustomMessageBox(self)

        # Re-enable pause button after dialog closes
        self.notify_dialog.finished.connect(lambda: self.pause_button.setEnabled(True))

        if self.notify_dialog.exec_() == QDialog.Accepted:
            for button in self.color_buttons.values():
                button.setEnabled(True)
        
        self.notify_dialog = None 

    def light_up_next_button(self):
        if self.current_index < len(self.sequence):
            self.button_sequence_sfx.play()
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
            QTimer.singleShot(400, lambda: button.setStyleSheet(original_color))  # Reset after 500ms
            self.current_index += 1
        else:
            self.timer.stop()
            self.notify_user_turn() 

    def handle_player_input(self, color):
        # Play the sound effect
        self.user_turn_sfx.play()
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
            QTimer.singleShot(100, self.game_over)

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

    def center_window(self):
        screen_geometry = QApplication.desktop().availableGeometry(self)
        screen_center = screen_geometry.center()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_center)
        self.move(window_geometry.topLeft())

    def game_over(self):
        self.timer.stop()
        self.pause_button.setEnabled(False)  
        self.game_over_dialog = GameOverWindow(self)
        self.gameover_sfx.play()
        self.game_over_dialog.update_scores(self.current_score, self.highest_score)
        self.game_over_dialog.finished.connect(lambda: self.pause_button.setEnabled(True))
        self.game_over_dialog.finished.connect(lambda: setattr(self, "game_over_dialog", None))
        self.game_over_dialog.exec_()

    def home_window(self):
        self.buttons_sfx.play()
        if hasattr(self, "timer") and self.timer.isActive():
            self.timer.stop()
        if hasattr(self, "notify_dialog") and self.notify_dialog is not None:
            self.notify_dialog.done(0)
            self.notify_dialog = None
        if hasattr(self, "pause_dialog") and self.pause_dialog is not None:
            self.pause_dialog.done(0)
            self.pause_dialog = None
        """Return to the GameMenu."""
        self.controller.show_game_menu()

    def resume_game(self):
        self.buttons_sfx.play()
        """Resume the game by restarting the timer and enabling buttons."""
        if hasattr(self, "timer") and not self.timer.isActive():
            self.timer.start(1000)  # Restart the timer
        for button in self.color_buttons.values():
            button.setEnabled(True)  # Enable the color buttons
        print("Game resumed.")
        
    def pause_window(self):
        self.buttons_sfx.play()
        """Pause the game and open the pause dialog."""
        if hasattr(self, "timer") and self.timer.isActive():
            self.timer.stop()  # Stop the sequence timer
        if hasattr(self, "notify_dialog") and self.notify_dialog is not None:
            self.notify_dialog.done(0)
            self.notify_dialog = None

        self.pause_dialog = PauseWindow(self)

        self.pause_dialog.resume_requested.connect(self.resume_game)
        self.pause_dialog.restart_requested.connect(self.start_game)
        self.pause_dialog.home_requested.connect(self.home_window)   # Re-enable after dialog closes
        self.pause_dialog.exec_()

        # Resume the timer if the game is resumed
        if hasattr(self, "timer") and not self.timer.isActive():
            self.timer.start(1000)

class CustomMessageBox(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        QApplication.beep()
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
            self.move(parent_center.x() - self.width() // 2,  
                      parent_center.y() - self.height() // 2)
        else:
            # Fallback: center on screen
            screen_geom = QApplication.primaryScreen().availableGeometry()
            center_x = (screen_geom.width() - self.width()) // 2   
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
        self.center_window()

        self.retry_button = self.findChild(QPushButton, "retry_button")
        if self.retry_button:
            self.retry_button.clicked.connect(self.retry_game)

        self.exit_button = self.findChild(QPushButton, "exit_button")
        if self.exit_button:
            self.exit_button.clicked.connect(self.exit_game)

                # Initialize pygame.mixer if not already initialized
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        self.buttons_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/pop_up.mp3")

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

        self.center_window()

    def center_window(self):
        self.adjustSize()
        if self.parent():
            # Use parent's geometry instead of frameGeometry to avoid offset
            parent_geom = self.parent().geometry()
            parent_center = parent_geom.center()
            self.move(parent_center.x() - self.width() // 2, parent_center.y() - self.height() // 2)
        else:
            # Fallback: center on screen
            screen_geom = QApplication.primaryScreen().availableGeometry()
            center_x = (screen_geom.width() - self.width()) // 2 
            center_y = (screen_geom.height() - self.height()) // 2
            self.move(center_x, center_y)

    def retry_game(self):
        self.buttons_sfx.play()
        if self.parent():
            self.parent().gameover_sfx.stop()
        self.close()
        if self.parent():
            self.parent().start_game()

    def exit_game(self):
        self.buttons_sfx.play()
        if self.parent():
            self.parent().gameover_sfx.stop()        
        self.close()
        if self.parent():
            self.parent().home_window()

class PauseWindow(QDialog):
    resume_requested = pyqtSignal()
    restart_requested = pyqtSignal()
    home_requested = pyqtSignal()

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
        if self.restart_button:
            self.restart_button.clicked.connect(self.restart_game)

        self.exit_button = self.findChild(QPushButton, "exit_button")
        if self.exit_button:
            self.exit_button.clicked.connect(self.close_window)

        self.center_window()
        
        # Initialize pygame.mixer if not already initialized
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        self.buttons_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/pop_up.mp3")


    def center_window(self):
        self.adjustSize()
        if self.parent():
            # Use parent's geometry instead of frameGeometry to avoid offset
            parent_geom = self.parent().geometry()
            parent_center = parent_geom.center()
            self.move(parent_center.x() - self.width() // 2, parent_center.y() - self.height() // 2)
        else:
            # Fallback: center on screen
            screen_geom = QApplication.primaryScreen().availableGeometry()
            center_x = (screen_geom.width() - self.width()) // 2 
            center_y = (screen_geom.height() - self.height()) // 2
            self.move(center_x, center_y)


    def showEvent(self, event):
        """Ensure the dialog is centered after it is shown."""
        self.center_window()
        super().showEvent(event)

    def resume_game(self):
        self.buttons_sfx.play()
        self.close()
        self.resume_requested.emit()

    def restart_game(self):
        self.buttons_sfx.play()
        self.close()
        self.restart_requested.emit()

    def close_window(self):
        self.buttons_sfx.play()
        self.close()
        if self.parent():
            self.parent().home_window()

class Settings(QFrame):
    def __init__(self, controller):
        super().__init__()
        try:
            uic.loadUi("C:/Workspace/PyStat_Game/ui/settings.ui", self)
            print("Settings UI loaded successfully.")
        except Exception as e:
            print(f"Error loading settings.ui: {e}")
        self.controller = controller
        self.setWindowTitle("Settings")
        self.setWindowFlags(Qt.FramelessWindowHint)  
        self.music_volume_slider() 
        self.sfx_volume_slider()

        self.close_button = self.findChild(QPushButton, "close_button")
        if self.close_button:
            self.close_button.clicked.connect(self.close_window)  
               
        # Initialize pygame.mixer if not already initialized
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        self.buttons_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/pop_up.mp3")

    def close_window(self):
        self.buttons_sfx.play()
        self.controller.show_game_menu()
    
    def music_volume_slider(self):
        self.volume_slider = self.findChild(QSlider, "music_horizontalSlider")
        self.volume_slider.setMinimum(0)
        self.volume_slider.setMaximum(100)
        self.volume_slider.setValue(10)  # Set default volume to 50%
        if self.volume_slider:
            self.volume_slider.valueChanged.connect(self.volume_control) 

    def volume_control(self,value):
        volume = value/100
        pygame.mixer.music.set_volume(volume)

    def sfx_volume_slider(self):
        self.sfx_slider = self.findChild(QSlider, "sfx_horizontalSlider")
        self.sfx_slider.setMinimum(0)
        self.sfx_slider.setMaximum(100)
        self.sfx_slider.setValue(10)  # Default to full volume
        if self.sfx_slider:
            self.sfx_slider.valueChanged.connect(self.sfx_volume_control)        

    def sfx_volume_control(self, value):
        volume = value / 100
        self.controller.set_sfx_volume(volume)

class Mechanics(QFrame):
    def __init__(self, controller):
        super().__init__()
        try:
            uic.loadUi("C:/Workspace/PyStat_Game/ui/mechanics.ui", self)
            print("Mechanics UI loaded successfully.")
        except Exception as e:
            print(f"Error loading settings.ui: {e}")
        self.controller = controller
        self.setWindowTitle("Settings")
        self.setWindowFlags(Qt.FramelessWindowHint)  

        # Initialize pygame.mixer if not already initialized
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        self.buttons_sfx = pygame.mixer.Sound("C:/Workspace/PyStat_Game/pop_up.mp3")
 

        self.close_button = self.findChild(QPushButton, "exit_button")
        if self.close_button:
            self.close_button.clicked.connect(self.close_window)  

    def close_window(self):
        self.buttons_sfx.play()
        self.controller.show_game_menu()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec_())