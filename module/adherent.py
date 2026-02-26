from db.connect import DBconnect


class Adherent:
    def __init__(self, nom, prenom, email):
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.db = DBconnect()

    def __str__(self):
        return f"-----> {self.prenom} | {self.nom} | {self.email}"

    def save_adherent(self):
        cursor = self.db.get_cursor()
        query = "INSERT INTO adherents(nom, prenom, email) VALUES (%s, %s, %s)"
        cursor.execute(query, (self.nom, self.prenom, self.email))
        self.db.commit()
        self.db.close()

