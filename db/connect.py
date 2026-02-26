import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

password_db = os.getenv("DATABASEPASSWORD")


class DBconnect:

    _instance = None

    def __new__(cls):
        try:
            if cls._instance is None:
                print("Creation connexion...")
            cls._instance = super().__new__(cls)
            cls._instance.connection = mysql.connector.connect(
                host="localhost",
                user="root",
                passwd=password_db,
                database="bibliothequesn",
            )
            return cls._instance
        except Exception as e:
            print(e)
    

    def get_cursor(self):
        return self.connection.cursor()

    def commit(self):
        self.connection.commit()



DBconnect()