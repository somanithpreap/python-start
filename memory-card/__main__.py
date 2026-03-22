from questions import question_bank

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget,  QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QRadioButton, QGroupBox
from random import randint

# Initial setup
app = QApplication([])
window = QWidget()
window.setWindowTitle('Memory Card')
window.resize(400, 200)
window.score = 0
window.answered_questions = 0

question_index = randint(0, len(question_bank) - 1)  # Keep track of the current question

# Widget and layouts setup
question = QLabel(question_bank[question_index]['question'])
question.setStyleSheet('font-size: 16px; font-weight: bold; padding-left: 35px')

radios: list[QRadioButton] = []
for option in question_bank[question_index]['options']:
    radios.append(QRadioButton(option))

answer_btn = QPushButton('Answer')

radio_group = QGroupBox('Answer options')
radio_group.setMinimumSize(300, 120)
layout_answer1 = QHBoxLayout()
layout_answer2 = QVBoxLayout()
layout_answer3 = QVBoxLayout()

layout_answer2.addWidget(radios[0])
layout_answer2.addWidget(radios[1])
layout_answer3.addWidget(radios[2])
layout_answer3.addWidget(radios[3])

layout_answer1.addLayout(layout_answer2)
layout_answer1.addLayout(layout_answer3)
radio_group.setLayout(layout_answer1)

layout_question = QHBoxLayout()
layout_question.addWidget(question)

layout_answer_btn = QHBoxLayout()
layout_answer_btn.addWidget(answer_btn, alignment = Qt.AlignCenter)

layout_main = QVBoxLayout()
layout_main.addLayout(layout_question)
layout_main.addWidget(radio_group, alignment = Qt.AlignCenter)
layout_main.addLayout(layout_answer_btn)

def start_test():
    if answer_btn.text() == 'Answer':
        show_result()
    else:
        show_question()

validity_label = QLabel()
validity_label.setHidden(True)
correct_answer_label = QLabel()
correct_answer_label.setHidden(True)
result_layout = QVBoxLayout()

result_layout.addWidget(validity_label, alignment = Qt.AlignCenter)
result_layout.addWidget(correct_answer_label, alignment = Qt.AlignCenter)
layout_answer1.addLayout(result_layout)

def show_result():
    answer_btn.setText('Next question')

    # Hide all radio buttons
    for i in range(len(radios)):
        radios[i].setHidden(True)
    radio_group.setTitle('Test result')

    correct_answer = question_bank[question_index]['answer']
    correct_answer_label.setText(f'The correct answer is: {question_bank[question_index]["options"][correct_answer]}')

    window.answered_questions += 1
    if radios[correct_answer].isChecked():
        window.score += 1
        validity_label.setText('Correct!')
        validity_label.setStyleSheet('color: green; font-size: 14px; font-weight: bold')
    else:
        validity_label.setText('Incorrect!')
        validity_label.setStyleSheet('color: red; font-size: 14px; font-weight: bold')
    
    validity_label.setHidden(False)
    correct_answer_label.setHidden(False)

    print('Statistics')
    print(' + Total questions:', window.answered_questions)
    print(' + Score:', window.score)
    print(' + Rating:', round(window.score / window.answered_questions * 100, 2), '%')
    print('---------------------------------\n')

def show_question():
    global question_index
    question_index += 1
    question_index = randint(0, len(question_bank) - 1)
    question.setText(question_bank[question_index]['question'])
    answer_btn.setText('Answer')
    radio_group.setTitle('Answer options')

    # Show all radio buttons and set their text to the current question's options
    for i in range(len(radios)):
        radios[i].setChecked(False)
        radios[i].setText(question_bank[question_index]['options'][i])
        radios[i].setHidden(False)

    validity_label.setHidden(True)
    correct_answer_label.setHidden(True)

# Event handling
answer_btn.clicked.connect(start_test)

# Render the app
window.setLayout(layout_main)
window.show()
app.exec_()
