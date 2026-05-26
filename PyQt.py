import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox
)

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Đăng Nhập')
        self.resize(300, 150)

        # Layouts
        vbox = QVBoxLayout()

        hbox_user = QHBoxLayout()
        hbox_pass = QHBoxLayout()
        hbox_btn = QHBoxLayout()

        # Username
        self.lbl_user = QLabel('Tên đăng nhập:')
        self.txt_user = QLineEdit()

        # Password
        self.lbl_pass = QLabel('Mật khẩu:')
        self.txt_pass = QLineEdit()
        self.txt_pass.setEchoMode(QLineEdit.Password)

        # Buttons
        self.btn_register = QPushButton('Đăng ký')
        self.btn_login = QPushButton('Đăng nhập')
        self.btn_forgot = QPushButton('Quên mật khẩu')

        # Events
        self.btn_login.clicked.connect(self.check_login)
        self.btn_forgot.clicked.connect(self.forgot_password)
        self.btn_register.clicked.connect(self.register_account)

        # Add widgets
        hbox_user.addWidget(self.lbl_user)
        hbox_user.addWidget(self.txt_user)

        hbox_pass.addWidget(self.lbl_pass)
        hbox_pass.addWidget(self.txt_pass)

        # Add buttons
        hbox_btn.addWidget(self.btn_register)
        hbox_btn.addWidget(self.btn_forgot)
        hbox_btn.addStretch(1)
        hbox_btn.addWidget(self.btn_login)

        # Main layout
        vbox.addLayout(hbox_user)
        vbox.addLayout(hbox_pass)
        vbox.addLayout(hbox_btn)

        self.setLayout(vbox)

    def check_login(self):
        username = self.txt_user.text()
        password = self.txt_pass.text()

        if username == 'admin' and password == 'admin123':
            QMessageBox.information(
                self,
                'Thành công',
                'Đăng nhập thành công!'
            )
        else:
            QMessageBox.warning(
                self,
                'Lỗi',
                'Sai tên đăng nhập hoặc mật khẩu!'
            )
    # ===== Register =====
    def register_account(self):
        QMessageBox.information(
            self,
            'Đăng ký',
            'Chức năng đăng ký tài khoản!'
        )

    def forgot_password(self):
        QMessageBox.information(
            self,
            'Quên mật khẩu',
            'Vui lòng liên hệ quản trị viên!'
        )


if __name__ == '__main__':
    app = QApplication(sys.argv)

    window = LoginWindow()
    window.show()

    sys.exit(app.exec_())