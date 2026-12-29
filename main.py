#ch 4.2.4. main.py

import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QVBoxLayout, QMessageBox, 
                             QPlainTextEdit, QHBoxLayout)
# QHBoxLayout 추가
from PyQt5.QtGui import QIcon

class Calculator(QWidget):

    def  __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):

        self.te1 = QPlainTextEdit()
        self.te1.setReadOnly(True)

        self.btn1 = QPushButton('Message',self)
        self.btn1.clicked.connect(self.activateMessage)

        self.btn2=QPushButton('Clear',self) #버튼 2 추가
        self.btn2.clicked.connect(self.clearMessage) #버튼 2 핸들러 함수 연결

        hbox = QHBoxLayout() # 수평 박스 레이이웃을 추가하고 버튼1, 2 추가
        hbox.addStretch(1) # 공백
        hbox.addWidget(self.btn1) # 버튼 1 배치
        hbox.addWidget(self.btn2) # 버튼 2 배치

        vbox = QVBoxLayout()
        vbox.addWidget(self.te1)
        vbox.addStretch(1)
        #vbox.addWidget(self.btn1)
        vbox.addLayout(hbox)
        vbox.addStretch(1)

        self.setLayout(vbox)

        self.setWindowTitle('Calculator')
        self.setWindowIcon(QIcon('icon.png'))
        self.resize(256,256)
        self.show()

    def activateMessage(self):
        # QMessageBox.information(self,"infomation", "Button clicked!")
        self.te1.appendPlainText("Button clicked!")

    def clearMessage(self): # 버튼 2 핸들러 함수 정의
        self.te1.clear()

if __name__=='__main__':
    app = QApplication(sys.argv)
    view = Calculator()
    sys.exit(app.exec_())