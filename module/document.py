from db.connect import DBconnect
from abc import ABC, abstractmethod


class Document(ABC):
    def __init__(self, titre, auteur, type_doc, theme):

        self.db = DBconnect()
        self.cursor = self.db.get_cursor()
        self.titre = titre
        self.auteur = auteur
        self.type = type_doc
        self.theme = theme
        self._est_disponible = True

    def __str__(self):
        disponible = True if self._est_disponible else False
        return f"--> {self.type} {self.titre} | {self.auteur} | {self.theme} : {disponible}"

    @property
    def est_disponible(self):
        return self._est_disponible

    @est_disponible.setter
    def est_disponiblle(self, valeur):
        if not isinstance(valeur, bool):
            raise TypeError("La valeur doit imperativement etre un booleen !!!")
        else:
            self._est_disponible = valeur

    @abstractmethod
    def emprunt(self):
        """Méthode abstraite : logique d'emprunt du document."""
        pass

    @abstractmethod
    def retourner(self):
        """Méthode abstraite : logique de retour du document."""
        pass
