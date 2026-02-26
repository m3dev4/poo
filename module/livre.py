from module.document import Document


class Livre(Document):
    def __init__(self, titre, auteur, theme):
        super().__init__(titre, auteur, "livre", theme)

    def emprunt(self):
        if self._est_disponible:
            self._est_disponible = False

    def retourner(self):
        if not self._est_disponible:
            print("Livre de nouveau disponible")
            self._est_disponible = True
