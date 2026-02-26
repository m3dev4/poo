from module.bibliotecaire import Bibliotecaire
import re

from module.livre import Livre
from module.magazine import Magazine

pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"


class Menu:
    def __init__(self):
        self.bibliotheque = Bibliotecaire()

    def interface(self):
        while True:
            print("1. Ajouter un membre")
            print("2. Ajouter un document")
            print("3. Valider un prêt")
            print("4. Afficher les membres")
            print("5. Afficher les documents")
            print("6. Afficher les documents emprunter")
            print("7. Retour")
            print("8. Quitter")

            choice = input("Entrez votre choix: ")

            match choice:
                case "1":
                    while True:
                        nom = input("Veuillez saisir le nom: ")
                        if not nom.isalpha():
                            print("Le nom ne peut contenir que des lettres.")
                            continue
                        else:
                            nom = nom.capitalize().strip()
                            break

                    while True:
                        prenom = input("Veuillez saisir le prenom: ")
                        if not prenom.isalpha():
                            print("Le prenom ne peut contenir que des lettres.")
                            continue
                        else:
                            prenom = prenom.capitalize().strip()
                            break

                    while True:
                        email = input("Veuillez saisir l'email: ").strip()
                        if re.match(pattern, email):
                            break
                        else:
                            print("Email invalide.")

                    self.bibliotheque.add_adhrent(nom, prenom, email)

                case "2":
                    type_doc = input(
                        "Veuillez saisir le type de document (Livre/Magazine): "
                    ).lower()
                    if type_doc == "livre":
                        while True:
                            titre = input("Veuillez saisir le titre du livre: ").strip()

                            if not titre.replace(" ", "").isalpha():
                                print("Le titre ne peut contenir que des lettres.")
                                continue

                            titre = titre.title()
                            break

                        auteur = input("Veuillez saisir l'auteur: ")

                        theme = input("Veuillez saisir le thème: ")

                        document = Livre(titre, auteur, theme)
                        self.bibliotheque.add_document(document)

                    if type_doc == "magazine":
                        while True:
                            titre = input(
                                "Veuillez saisir le titre du magazine: "
                            ).strip()

                            if not titre.replace(" ", "").isalpha():
                                print("Le titre ne peut contenir que des lettres.")
                                continue

                            titre = titre.title()
                            break

                        auteur = input("Veuillez saisir l'auteur: ")

                        theme = input("Veuillez saisir le thème: ")

                        document = Magazine(titre, auteur, theme)
                        self.bibliotheque.add_document(document)

                case "3":
                    id_adherent = input(
                        "Quel membre voulez vous assignez un emprunt ? Veuillez spécifier le numero exacte:  "
                    )
                    id_document = input("Veuillez saisir l'id du document: ")
                    self.bibliotheque.valid_pret(id_adherent, id_document)

                case "4":
                    self.bibliotheque.show_all_adherents()

                case "5":
                    self.bibliotheque.show_all_documents()

                case "6":
                    self.bibliotheque.afficher_emprunt()

                case "7":
                    id_adherent = input("Veuillez saisir l'id du membre: ")
                    id_document = input("Veuillez saisir l'id du document: ")
                    self.bibliotheque.retour(id_adherent, id_document)

                case "8":
                    print("Au revoir !")
                    exit()
                
                case _:
                    print("Choix invalide. Veuillez réessayer.")

menu = Menu()
menu.interface()
