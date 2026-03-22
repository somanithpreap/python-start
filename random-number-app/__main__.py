from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
from random import randint

# Create the app and main window
app = QApplication([])
main_window = QWidget()
main_window.setWindowTitle("Winner identifier")
main_window.resize(400, 200)

# Create widgets
text = QLabel("Click to find out the winner")
winner = QLabel('?')
button = QPushButton("Generate")

font = winner.font()
font.setPointSize(72)
winner.setFont(font)

# Set up layout
line = QVBoxLayout()
line.addWidget(text, alignment=Qt.AlignCenter)
line.addWidget(winner, alignment=Qt.AlignCenter)
line.addWidget(button, alignment=Qt.AlignCenter)
main_window.setLayout(line)

# Event handler functions
def show_winner():
    winner_number = randint(1, 100)
    winner.setText(str(winner_number))
    text.setText("Winner")

# Event connections (listener -> handler)
button.clicked.connect(show_winner)

# Render the app
main_window.show()
app.exec_()