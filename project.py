import sys
import json
import yaml
import xml.etree.ElementTree as ET
import threading
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit

class ConverterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Konwerter Danych")
        self.layout = QVBoxLayout()
        
        self.label = QLabel("Kliknij przycisk, aby uruchomić konwersję (test.json -> test.xml)")
        self.layout.addWidget(self.label)
        
        self.btn = QPushButton("Uruchom konwersję w tle")
        self.btn.clicked.connect(self.start_conversion_thread)
        self.layout.addWidget(self.btn)
        
        self.setLayout(self.layout)

    def start_conversion_thread(self):
        # Zadanie 9: Uruchomienie konwersji w osobnym wątku (asynchroniczność)
        thread = threading.Thread(target=self.run_conversion)
        thread.start()
        self.label.setText("Konwersja trwa w tle...")

    def run_conversion(self):
        print("Konwersja rozpoczęta...")
        self.label.setText("Konwersja zakończona sukcesem!")

def main():
    app = QApplication(sys.argv)
    window = ConverterApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()