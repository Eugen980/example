import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QFileDialog, QLabel, QMessageBox, QDesktopWidget
from converter import FileConverter

class FileConverterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Конвертор файлов')
        self.setFixedSize(400, 200)

        layout = QVBoxLayout()

        self.lbl_file_name = QLabel('Файл не выбран')
        layout.addWidget(self.lbl_file_name)

        self.btn_select_file = QPushButton('Выбрать файл', self)
        self.btn_select_file.clicked.connect(self.selectFile)
        layout.addWidget(self.btn_select_file)

        self.btn_convert_csv = QPushButton('Конвертировать в формат CSV', self)
        self.btn_convert_csv.clicked.connect(self.convertToCSV)
        layout.addWidget(self.btn_convert_csv)

        self.btn_convert_xml = QPushButton('Конвертировать в формат XML', self)
        self.btn_convert_xml.clicked.connect(self.convertToXML)
        layout.addWidget(self.btn_convert_xml)

        self.btn_convert_json = QPushButton('Конвертировать в формат JSON', self)
        self.btn_convert_json.clicked.connect(self.convertToJSON)
        layout.addWidget(self.btn_convert_json)

        self.setLayout(layout)

        self.center()

    def center(self):
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

    def selectFile(self):
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getOpenFileName(self, "Выберите файл", "", "All Files (*)", options=options)
        if file_path:
            self.file_path = file_path
            self.lbl_file_name.setText('Выбранный файл: ' + file_path.split('/')[-1])

    def showSuccessDialog(self, converted_file_path):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText(f"Файл успешно сконвертирован: {converted_file_path}")
        msg.setWindowTitle("Успешная конвертация")
        msg.exec_()

    def showErrorDialog(self):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Warning)
        msg.setText("Файл уже в данном формате")
        msg.setWindowTitle("Ошибка")
        msg.exec_()

    def convertToCSV(self):
        if hasattr(self, 'file_path'):
            csv_file_path = FileConverter.convertToCSV(self.file_path)
            if csv_file_path:
                self.showSuccessDialog(csv_file_path)
            else:
                self.showErrorDialog()

    def convertToXML(self):
        if hasattr(self, 'file_path'):
            xml_file_path = FileConverter.convertToXML(self.file_path)
            if xml_file_path:
                self.showSuccessDialog(xml_file_path)
            else: 
                self.showErrorDialog()

    def convertToJSON(self):
        if hasattr(self, 'file_path'):
            json_file_path = FileConverter.convertToJSON(self.file_path)
            if json_file_path:
                self.showSuccessDialog(json_file_path)
            else:
                self.showErrorDialog()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    converter_app = FileConverterApp()
    converter_app.show()
    sys.exit(app.exec_())