from PySide6.QtWidgets import QMenuBar
from PySide6.QtCore import Signal

from . import mfile
from . import mhelp

class Main(QMenuBar):
    exit = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.__file_menu = mnu = mfile.Menu(parent=self)
        mnu.exit.connect(self.exit)

        self.addMenu(mnu)
        self.__help_menu = mnu = mhelp.Menu(parent=self)
        self.addMenu(mnu)