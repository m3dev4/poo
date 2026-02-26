from module.document import Document


class Magazine(Document):
    def __init__(self, titre, auteur, theme):
        super().__init__(titre, auteur, "magazine", theme)

    def emprunt(self):
        if self._est_disponible:
            self._est_disponible = False

    def retourner(self):
        if not self._est_disponible:
            print("magazine de nouveau disponible")
            self._est_disponible = True
