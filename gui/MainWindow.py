from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QTabWidget
from PySide6.QtCore import Slot

# from gui.tabs.user_tab import UserTab
# from gui.tabs.site_payments_tab import SitePaymentsTab
# from gui.utils.site_api import SiteApi
# from site_client import get_site_config
from . import menu


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Route map")
        self.resize(900, 70)




        self.menu = menu.Main(self)
        self.menu.exit.connect(self.close)
        self.setMenuBar(self.menu)


