from PySide6.QtWidgets import QMenu
from PySide6.QtCore import Signal
from .ExitAction import ExitAction


class Menu(QMenu):
    exit = Signal()
    settings_db = Signal()
    settings_site = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setTitle(self.tr('Файл'))

        #Здесь будут располагаться другие пункты меню


        self.__exit_action = act = ExitAction(parent=self)
        act.triggered.connect(self.exit)
        act.setShortcut("Ctrl+Q")
        self.addAction(act)