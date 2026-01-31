from PySide6.QtWidgets import QMenu
from .AboutAction import AboutAction


class Menu(QMenu):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setTitle(self.tr('Справка'))

        # Здесь будут располагаться другие пункты меню

        self.addSeparator()

        self.__about_action = act = AboutAction(parent=self)
        self.addAction(act)
