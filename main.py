import sys
import os
from PyQt6.QtWidgets import QApplication
from ui.main_window import AudioLabWindow
from core.updater import schedule_update_check

def main():
    app = QApplication(sys.argv)
    window = AudioLabWindow()
    window.show()
    schedule_update_check(window)
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
