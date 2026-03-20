import mysql.connector
from mysql.connector import Error

class DBHandler:
    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host="localhost",
                port=3306,
                user="root",
                passwd="1234",
                database="projektverwaltung99"
            )
            self.cursor = self.connection.cursor(dictionary=True)
        except Error as e:
            print(f"❌ Verbindung fehlgeschlagen: {e}")
            self.connection = None

    def insert_mitarbeiter(self, m):
        try:
            query = """
                INSERT INTO mitarbeiter (personalnummer, vorname, nachname, geburtsdatum,
                                         strasse, hausnummer, ort, ressort, rolle)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            self.cursor.execute(query, (
                m.Personalnummer, m.Vorname, m.Nachname, m.Geburtsdatum,
                m.Straße, m.Hausnummer, m.Ort, m.Ressort, m.Rolle
            ))
            self.connection.commit()
            print("✅ Mitarbeiter erfolgreich eingefügt.")
        except Error as e:
            print(f"❌ Fehler beim Einfügen: {e}")
            self.connection.rollback()

    def get_mitarbeiter_by_pnr(self, personalnummer):
        self.cursor.execute("SELECT * FROM mitarbeiter WHERE personalnummer=%s", (personalnummer,))
        return self.cursor.fetchone()

    def delete_mitarbeiter(self, personalnummer):
        self.cursor.execute("DELETE FROM mitarbeiter WHERE personalnummer=%s", (personalnummer,))
        self.connection.commit()

    def close(self):
        self.cursor.close()
        self.connection.close()