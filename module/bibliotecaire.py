from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

from db.connect import DBconnect
from module.adherent import Adherent


class Bibliotecaire:
    def __init__(self):
        self.adherents = []
        self.document = []
        self.db = DBconnect()
        self.cursor = self.db.get_cursor()

    # Adhrents
    def add_adhrent(self, nom, prenom, email):
        adherent = Adherent(nom, prenom, email)
        adherent.save_adherent()
        self.adherents.append(adherent)
        print("Memebre créer avec success ✅")

    def show_all_adherents(self):
        query = "SELECT * FROM adherents"
        self.cursor.execute(query)
        adherents = self.cursor.fetchall()

        if not adherents:
           console.print(Panel("Aucun membre trouvé ❌", border_style="red"))
           return

        table = Table(title="👥 Liste des Membres", box=box.ROUNDED)
        table.add_column("ID", justify="center", style="cyan")
        table.add_column("Nom", style="green")
        table.add_column("Prénom", style="magenta")
        table.add_column("Email", style="yellow")

        for adherent in adherents:
            table.add_row(
                str(adherent[0]),
                adherent[1],
                adherent[2],
                adherent[3],
            )

        console.print(table)

    # Documents
    def add_document(self, document):
        query = """
            INSERT INTO documents(titre, auteur, theme, type, `disponibilite`
            ) VALUES (%s, %s, %s, %s, %s)
        """
        self.cursor.execute(
            query,
            (
                document.titre,
                document.auteur,
                document.theme,
                document.type,
                document.est_disponible,
            ),
        )
        self.db.commit()

    def show_all_documents(self):
        query = "SELECT * FROM documents"
        self.cursor.execute(query)
        documents = self.cursor.fetchall()
        for document in documents:
            convertToList = list(document)
            if convertToList[5] == 0:
                convertToList[5] = "Non"
            else:
                convertToList[5] = "Oui"
            print(
                f"-----> Titre: {document[1]} | Auteur: {document[2]} | Type: {document[3]} | Thème: {document[4]} | Disponibilité: {convertToList[5]}"
            )

    # Validation pret
    def valid_pret(self, id_adherent, id_document):
        id_adherent = int(id_adherent)
        id_document = int(id_document)
        try:
            self.cursor.execute(
                "SELECT id, disponibilite FROM documents WHERE id = %s",
                (id_document,),
            )
            document_row = self.cursor.fetchone()
            if not document_row:
                print("Document inexistant ❌")
                return

            disponibilite = document_row[1]
            if disponibilite in (0, False, "0"):
                print("Document non disponible ❌")
                return

            self.cursor.execute(
                "SELECT id FROM adherents WHERE id = %s",
                (id_adherent,),
            )
            adherent_row = self.cursor.fetchone()
            if not adherent_row:
                print("Adherent inexistant ❌")
                return

            query = """INSERT INTO emprunts (id_document, id_adherent, date_emprunt)
                   VALUES (%s, %s, NOW())"""
            self.cursor.execute(query, (id_document, id_adherent))

            # mise à jour disponibilité
            update_query = """UPDATE documents
                          SET disponibilite = FALSE
                          WHERE id = %s"""
            self.cursor.execute(update_query, (id_document,))

            self.db.commit()
            print("Emprunt enregistré ✅")

        except Exception as e:
            print(e)

    # Retour document
    def retour(self, id_document, id_adherent):
        id_adherent = int(id_adherent)
        id_document = int(id_document)
        try:
            # Vérifier si l'emprunt existe
            self.cursor.execute(
                "SELECT id FROM emprunts WHERE id_document = %s AND id_adherent = %s",
                (id_document, id_adherent),
            )
            emprunt_row = self.cursor.fetchone()
            if not emprunt_row:
                print("Cet emprunt n'existe pas ❌")
                return

            # Supprimer l'emprunt
            delete_query = (
                "DELETE FROM emprunts WHERE id_document = %s AND id_adherent = %s"
            )
            self.cursor.execute(delete_query, (id_document, id_adherent))

            # Mettre à jour la disponibilité du document
            update_query = """UPDATE documents
                          SET disponibilite = TRUE
                          WHERE id = %s"""
            self.cursor.execute(update_query, (id_document,))

            self.db.commit()
            print("Retour enregistré ✅")

        except Exception as e:
            print(e)

    # afficher emprunt
    def afficher_emprunt(self):
        query = """
        SELECT e.id, e.date_emprunt, a.nom, a.prenom, d.titre
        FROM emprunts e
        JOIN adherents a ON e.id_adherent = a.id
        JOIN documents d ON d.id = e.id_document
        """

        self.cursor.execute(query)
        emprunts = self.cursor.fetchall()

        if not emprunts:
            console.print(Panel("Aucun emprunt en cours ❌", border_style="red"))
            return

        table = Table(title="📖 Emprunts en cours", box=box.ROUNDED)

        table.add_column("ID", justify="center", style="cyan")
        table.add_column("Adhérent", style="green")
        table.add_column("Document", style="magenta")
        table.add_column("Date", style="yellow")

        for emp in emprunts:
            table.add_row(
                str(emp[0]),
                f"{emp[3]} {emp[2]}",
                emp[4],
                str(emp[1]),
            )

        console.print(table)