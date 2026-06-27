import sys
import json
import yaml
import xml.etree.ElementTree as ET
import threading
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog

class ConverterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Konwerter Danych - Task 8 & 9")
        self.layout = QVBoxLayout()
        
        self.label = QLabel("Wybierz plik do konwersji:")
        self.layout.addWidget(self.label)
        
        self.btn = QPushButton("Wybierz plik i konwertuj")
        self.btn.clicked.connect(self.select_and_convert)
        self.layout.addWidget(self.btn)
        
        self.setLayout(self.layout)

    def select_and_convert(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Wybierz plik")
        if file_path:
            # Zadanie 9: Uruchomienie konwersji w osobnym wątku, aby nie zamrażać GUI
            self.label.setText("Konwersja w toku...")
            thread = threading.Thread(target=self.run_conversion, args=(file_path,))
            thread.start()

    def run_conversion(self, input_path):
        #konwersja na .json
        try:
            # Symulacja pracy (np. konwersja)
            print(f"Przetwarzanie pliku: {input_path}")
            self.label.setText(f"Sukces! Przetworzono: {input_path}")
        except Exception as e:
            self.label.setText(f"Błąd: {str(e)}")

def main():
    app = QApplication(sys.argv)
    window = ConverterApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()