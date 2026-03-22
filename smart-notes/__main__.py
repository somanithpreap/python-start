from PyQt5.QtWidgets import QApplication, QVBoxLayout, QHBoxLayout, QWidget, QLabel, QPushButton, QTextEdit, QLineEdit, QListWidget, QMessageBox, QInputDialog
import json

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Notes")
        self.resize(1200, 800)

        self.filename = ""
        self.notes = {}

        container = QHBoxLayout()
        right_panel = QVBoxLayout()

        self.textbox = QTextEdit()
        self.textbox.setFixedWidth(800)
        container.addWidget(self.textbox)

        # ============ NOTES PANEL ==============
        notes_container = QVBoxLayout()
        notes_list_label = QLabel("List of notes")
        self.notes_list = QListWidget()
        
        self.notes_list.itemClicked.connect(self.open_note)

        notes_btn_container = QHBoxLayout()
        create_note_btn = QPushButton("Create note")
        delete_note_btn = QPushButton("Delete note")
        save_note_btn = QPushButton("Save note")
        notes_btn_container.addWidget(create_note_btn)
        notes_btn_container.addWidget(delete_note_btn)

        create_note_btn.clicked.connect(self.create_note)
        delete_note_btn.clicked.connect(self.delete_note)
        save_note_btn.clicked.connect(self.save_note)

        notes_container.addWidget(notes_list_label)
        notes_container.addWidget(self.notes_list)
        notes_container.addLayout(notes_btn_container)
        notes_container.addWidget(save_note_btn)
        right_panel.addLayout(notes_container)

        # ============ TAGS PANEL ==============
        tags_container = QVBoxLayout()
        tags_list_label = QLabel("List of tags")
        self.tags_list = QListWidget()

        tags_btn_container = QHBoxLayout()
        self.tag_input = QLineEdit()
        self.tag_input.setPlaceholderText("Enter tag...")

        tag_btn = QPushButton("Add to note")
        untag_btn = QPushButton("Delete tag")
        search_by_tags_btn = QPushButton("Search notes by tag")
        tags_btn_container.addWidget(tag_btn)
        tags_btn_container.addWidget(untag_btn)

        tag_btn.clicked.connect(self.add_tag)
        untag_btn.clicked.connect(self.delete_tag)
        search_by_tags_btn.clicked.connect(self.search_by_tags)

        tags_container.addWidget(tags_list_label)
        tags_container.addWidget(self.tags_list)
        tags_container.addWidget(self.tag_input)
        tags_container.addLayout(tags_btn_container)
        tags_container.addWidget(search_by_tags_btn)
        right_panel.addLayout(tags_container)

        container.addLayout(right_panel)
        self.setLayout(container)

    def load_notes(self, filename):
        self.filename = filename
        try:
            with open(filename, 'r') as f:
                self.notes = json.load(f)
        except FileNotFoundError:
            with open(filename, 'w') as f:
                f.write("{}")
        self.update_notes_list()

    def update_notes_list(self):
        self.notes_list.clear()
        for note_name in self.notes.keys():
            self.notes_list.addItem(note_name)
    
    def save_notes(self):
        with open(self.filename, 'w') as f:
            json.dump(self.notes, f)

    def create_note(self):
        note_name, ok = QInputDialog.getText(self, "Create new note", "Enter note name:")
        if ok and note_name:
            if note_name in self.notes:
                QMessageBox.warning(None, "Error", "Note with this name already exists!")
                return
            self.notes[note_name] = {"text": "", "tags": []}
            self.save_notes()
            self.update_notes_list()

    def delete_note(self):
        selected_note = self.notes_list.currentItem()
        if not selected_note:
            QMessageBox.warning(self, "Error", "No note selected!")
            return
        note_name = selected_note.text()
        if note_name not in self.notes:
            QMessageBox.warning(None, "Error", "Note with this name does not exist!")
            return
        del self.notes[note_name]
        self.save_notes()
        self.update_notes_list()

    def open_note(self):
        selected_note = self.notes_list.currentItem()
        if not selected_note:
            QMessageBox.warning(self, "Error", "No note selected!")
            return
        note_name = selected_note.text()
        note_content = self.notes[note_name]["text"]
        self.textbox.setText(note_content)  # Display the note content in the textbox

        # Display the tags for the selected note
        self.tags_list.clear()
        for tag in self.notes[note_name]["tags"]:
            self.tags_list.addItem(tag)

    def save_note(self):
        selected_note = self.notes_list.currentItem()
        if not selected_note:
            QMessageBox.warning(self, "Error", "No note selected!")
            return
        note_name = selected_note.text()
        self.notes[note_name]["text"] = self.textbox.toPlainText()
        self.save_notes()
    
    def add_tag(self):
        selected_note = self.notes_list.currentItem()
        if not selected_note:
            QMessageBox.warning(self, "Error", "No note selected!")
            return
        note_name = selected_note.text()
        tag_name = self.tag_input.text().strip()
        if not tag_name:
            QMessageBox.warning(self, "Error", "Tag name cannot be empty!")
            return
        if tag_name in self.notes[note_name]["tags"]:
            QMessageBox.warning(self, "Error", "This tag already exists for the note!")
            return
        self.notes[note_name]["tags"].append(tag_name)
        self.save_notes()
        self.tags_list.addItem(tag_name)
    
    def delete_tag(self):
        selected_note = self.notes_list.currentItem()
        if not selected_note:
            QMessageBox.warning(self, "Error", "No note selected!")
            return
        note_name = selected_note.text()
        selected_tag = self.tags_list.currentItem()
        if not selected_tag:
            QMessageBox.warning(self, "Error", "No tag selected!")
            return
        tag_name = selected_tag.text()
        self.notes[note_name]["tags"].remove(tag_name)
        self.save_notes()
        self.tags_list.takeItem(self.tags_list.row(selected_tag))
    
    def search_by_tags(self):
        tag_name = self.tag_input.text().strip()
        matching_notes = []
        if not tag_name:
            matching_notes = list(self.notes.keys())
        else:
            for note_name, note_data in self.notes.items():
                if tag_name in note_data["tags"]:
                    matching_notes.append(note_name)

        if not matching_notes:
            QMessageBox.information(self, "No results", "No notes found with the specified tag.")
            return
        self.notes_list.clear()
        for note_name in matching_notes:
            self.notes_list.addItem(note_name)

# Create and run the application
app = QApplication([])
window = MainWindow()
window.show()
window.load_notes("notes.json")
app.exec_()