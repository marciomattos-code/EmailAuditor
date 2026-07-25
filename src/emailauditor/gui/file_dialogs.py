from PySide6.QtWidgets import QFileDialog

class FileDialogs:
    @staticmethod
    def open_file(parent=None):
        return QFileDialog.getOpenFileName(parent)
