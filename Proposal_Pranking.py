import sys
import random
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel
from PyQt6.QtCore import Qt
class Ui_MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.timer = QTimer(self)
        self.setWindowTitle("Marry Me ")
        self.button = QPushButton("YESssssssSSSSssssSSss",self)
        self.button2 = QPushButton("No", self)
        self.button.setObjectName("button")
        self.button2.setObjectName("button2")
        self.label = QLabel("Will You Marry Me?",self)
        self.button.clicked.connect(self.yes_clicked)
        self.button2.clicked.connect(self.no_clicked)
        self.initUi()
        self.mean_phrases = [
            "HAHAHAH YOU CANNOT DO IT LMAO JUST CHOOSE YES",
            "Access Denied. Try again, loser. 💖",
            "Error 404: 'No' option not found in your reality.",
            "Are you blind? The YES button is right there.",
            "Keep trying, that button does absolutely nothing. No is an illusion.",
            "Wrong answer. I will delete your system32 folder if you try that again."
        ]
    def initUi(self):
        self.label.setGeometry(60,50,600,300)
        self.label.setStyleSheet("font-weight: bold;"
                                 "font-size: 23px")
        self.setGeometry(740,100,666,600)
        self.button.setGeometry(100,340,180,30)
        self.button2.setGeometry(379,340,180,30)
        self.button.setStyleSheet("color: black;"
                                  "font-family: Verdana;"
                                  "font-weight: bold;"
                                  "border-radius: 5px;"
                                  "border: 1px solid black;"

                                  )
        self.button2.setStyleSheet("color: black;"
                                  "font-family: Verdana;"
                                   "font-weight: bold;"
                                   "border: 1px solid black;"
                                   "border-radius: 5px;"
                                   )
        self.setStyleSheet("""
                    QMainWindow {
                        background-color: pink;
                    }
                    QPushButton#button:hover {
                        color: #ff69b4;
                        background-color: #ffe4e1; 
                    }
                    QPushButton#button2:hover {
                        color: red;
                        background-color: #ffe4e1;
                    }
                """)
    def yes_clicked(self):
        self.label.setText("YeSSSSSS I LOVE UUUUU SO FUCKING MUCHHHH")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    def no_clicked(self):
        a = random.randint(1,660)
        b = random.randint(1,660)
        c = random.randint(1,600)
        d = random.randint(1,660)
        insult = random.choice(self.mean_phrases)
        self.label.setText(insult)
        self.label.setWordWrap(True)
        self.button2.setGeometry(a,b,c,d)
        self.button2.raise_()
def main():
    app = QApplication(sys.argv)
    window = Ui_MainWindow()
    window.show()
    sys.exit(app.exec())
if __name__ == "__main__":
    main()
