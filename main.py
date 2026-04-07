#Nama: Cindy Natasya Aulia Putri
#NIM: F1D02310109
#Kelas: C

import sys
import os
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QFileDialog, 
    QMessageBox, QStyle, QFontDialog, QLabel, QDialog, 
    QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QGridLayout
)
from PySide6.QtGui import QAction, QKeySequence, QTextCursor, QTextDocument
from PySide6.QtCore import Qt

class FindReplaceDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.setWindowTitle("Find and Replace")
        self.setFixedSize(350, 150)
        
        layout = QGridLayout(self)

        # Input Fields
        self.find_input = QLineEdit()
        self.find_input.setPlaceholderText("Cari kata...")
        self.replace_input = QLineEdit()
        self.replace_input.setPlaceholderText("Ganti dengan...")
        
        layout.addWidget(QLabel("Cari:"), 0, 0)
        layout.addWidget(self.find_input, 0, 1)
        layout.addWidget(QLabel("Ganti:"), 1, 0)
        layout.addWidget(self.replace_input, 1, 1)

        # Buttons
        self.btn_find = QPushButton("Find Next")
        self.btn_replace = QPushButton("Replace")
        self.btn_replace_all = QPushButton("Replace All")

        layout.addWidget(self.btn_find, 0, 2)
        layout.addWidget(self.btn_replace, 1, 2)
        layout.addWidget(self.btn_replace_all, 2, 2)

        # Connect Signals
        self.btn_find.clicked.connect(self.find_next)
        self.btn_replace.clicked.connect(self.replace)
        self.btn_replace_all.clicked.connect(self.replace_all)

    def find_next(self):
        text = self.find_input.text()
        if text:
            res = self.parent.text_edit.find(text)
            if not res:
                cursor = self.parent.text_edit.textCursor()
                cursor.movePosition(QTextCursor.Start)
                self.parent.text_edit.setTextCursor(cursor)
                if not self.parent.text_edit.find(text):
                    QMessageBox.information(self, "Find", "Teks tidak ditemukan.")

    def replace(self):
        cursor = self.parent.text_edit.textCursor()
        if cursor.hasSelection() and cursor.selectedText() == self.find_input.text():
            cursor.insertText(self.replace_input.text())
            self.find_next() 
        else:
            self.find_next()

    def replace_all(self):
        text = self.find_input.text()
        replace_text = self.replace_input.text()
        if text:
            content = self.parent.text_edit.toPlainText()
            new_content = content.replace(text, replace_text)
            self.parent.text_edit.setPlainText(new_content)
            QMessageBox.information(self, "Replace All", "Semua teks berhasil diganti.")

class NotepadClone(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Untitled - Notepad")
        self.setGeometry(100, 100, 900, 600)
        
        self.current_file = None
        self.is_modified = False
        
        self.setup_ui()
        self.create_actions()
        self.create_menus()
        self.create_toolbars()
        self.apply_stylesheet()
        self.update_status()

    def setup_ui(self):
        self.text_edit = QTextEdit()
        self.setCentralWidget(self.text_edit)
        self.text_edit.textChanged.connect(self.on_text_changed)
        self.text_edit.cursorPositionChanged.connect(self.update_status)

    def apply_stylesheet(self):
        self.setStyleSheet("""
            QMainWindow { background-color: #2c3e50; }
            QTextEdit { 
                background-color: #ffffff; color: #2c3e50; 
                font-family: 'Consolas'; font-size: 11pt; border: 5px solid #ecf0f1;
            }
            QMenuBar { background-color: #34495e; color: white; padding: 5px; }
            QMenuBar::item:selected { background-color: #1abc9c; }
            QToolBar { background-color: #ecf0f1; border: none; padding: 5px; spacing: 10px; }
            QToolButton { color: #000000; font-weight: bold; }
            QStatusBar { background-color: #bdc3c7; color: #2c3e50; font-weight: bold; }
        """)

    def create_actions(self):
        style = self.style()
        # File Actions
        self.new_act = QAction("📄 New", self, shortcut=QKeySequence.New, triggered=self.new_file)
        self.open_act = QAction("📂 Open", self, shortcut=QKeySequence.Open, triggered=self.open_file)
        self.save_act = QAction("💾 Save", self, shortcut=QKeySequence.Save, triggered=self.save_file)
        self.exit_act = QAction("Exit", self, triggered=self.close)

        # Edit Actions
        self.undo_act = QAction("Undo", self, shortcut=QKeySequence.Undo, triggered=self.text_edit.undo)
        self.redo_act = QAction("Redo", self, shortcut=QKeySequence.Redo, triggered=self.text_edit.redo)
        self.cut_act = QAction("✂ Cut", self, shortcut=QKeySequence.Cut, triggered=self.text_edit.cut)
        self.copy_act = QAction("📋 Copy", self, shortcut=QKeySequence.Copy, triggered=self.text_edit.copy)
        self.paste_act = QAction("📌 Paste", self, shortcut=QKeySequence.Paste, triggered=self.text_edit.paste)
        self.select_all_act = QAction("Select All", self, shortcut=QKeySequence.SelectAll, triggered=self.text_edit.selectAll)

        # Format Actions
        self.font_act = QAction("Font...", self, triggered=self.change_font)
        self.wrap_act = QAction("Word Wrap", self, checkable=True, triggered=self.toggle_wrap)
        self.wrap_act.setChecked(True)
        self.find_act = QAction("🔍 Find", self, shortcut="Ctrl+F", triggered=self.show_find_dialog)

    def create_menus(self):
        menu = self.menuBar()
        file_menu = menu.addMenu("&File")
        file_menu.addActions([self.new_act, self.open_act, self.save_act])
        file_menu.addAction(self.exit_act)
        
        edit_menu = menu.addMenu("&Edit")
        edit_menu.addActions([self.undo_act, self.redo_act, self.cut_act, self.copy_act, self.paste_act, self.select_all_act])
        
        format_menu = menu.addMenu("&Format")
        format_menu.addActions([self.font_act, self.wrap_act])

    def create_toolbars(self):
        toolbar = self.addToolBar("Main")
        toolbar.addActions([self.new_act, self.open_act, self.save_act])
        toolbar.addSeparator()
        toolbar.addActions([self.cut_act, self.copy_act, self.paste_act])
        toolbar.addSeparator()
        toolbar.addAction(self.find_act)

    def update_status(self):
        cursor = self.text_edit.textCursor()
        line = cursor.blockNumber() + 1
        char = len(self.text_edit.toPlainText())
        self.statusBar().showMessage(f" Baris: {line} | Karakter: {char} | UTF-8")

    def on_text_changed(self):
        self.is_modified = True
        self.update_title()

    def update_title(self):
        name = os.path.basename(self.current_file) if self.current_file else "Untitled"
        star = " *" if self.is_modified else ""
        self.setWindowTitle(f"{name}{star} — Notepad")

    def show_find_dialog(self):
        self.dialog = FindReplaceDialog(self)
        self.dialog.show()

    def new_file(self):
        if self.maybe_save():
            self.text_edit.clear()
            self.current_file = None
            self.is_modified = False
            self.update_title()

    def open_file(self):
        if self.maybe_save():
            path, _ = QFileDialog.getOpenFileName(self, "Open File", "", "Text Files (*.txt);;All Files (*)")
            if path:
                with open(path, 'r') as f: self.text_edit.setPlainText(f.read())
                self.current_file = path
                self.is_modified = False
                self.update_title()

    def save_file(self):
        if not self.current_file:
            path, _ = QFileDialog.getSaveFileName(self, "Save As", "untitled.txt", "Text Files (*.txt)")
            if not path: return False
            self.current_file = path
        with open(self.current_file, 'w') as f: f.write(self.text_edit.toPlainText())
        self.is_modified = False
        self.update_title()
        return True

    def maybe_save(self):
        if not self.is_modified: return True
        ret = QMessageBox.warning(self, "Notepad", "Simpan perubahan?", QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel)
        if ret == QMessageBox.Save: return self.save_file()
        return ret == QMessageBox.Discard

    def change_font(self):
        ok, font = QFontDialog.getFont(self.text_edit.font(), self)
        if ok: self.text_edit.setFont(font)

    def toggle_wrap(self):
        mode = QTextEdit.WidgetWidth if self.wrap_act.isChecked() else QTextEdit.NoWrap
        self.text_edit.setLineWrapMode(mode)

    def closeEvent(self, event):
        if self.maybe_save(): event.accept()
        else: event.ignore()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NotepadClone()
    window.show()
    sys.exit(app.exec())