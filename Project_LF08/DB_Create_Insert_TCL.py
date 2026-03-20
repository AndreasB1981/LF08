import sys
import mysql.connector
from mysql.connector import Error


def create_and_insert():
    try:
        # Verbindung zum MySQL-Server herstellen
        connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            passwd="Root1234"
        )
    except Error as e:
        print(f"Keine Verbindung zum Server: {e}")
        sys.exit(0)

    cursor = connection.cursor()

    try:
        # Vorherige Datenbank löschen und neu anlegen
        cursor.execute("DROP DATABASE IF EXISTS projektverwaltung99")
        cursor.execute("CREATE DATABASE projektverwaltung99")
        cursor.execute("USE projektverwaltung99")

        cursor.execute("""
            CREATE TABLE mitarbeiter (
                id INT NOT NULL AUTO_INCREMENT,
                personalnummer VARCHAR(10) UNIQUE,
                vorname VARCHAR(100) DEFAULT NULL,
                nachname VARCHAR(100) NOT NULL,
                geburtsdatum VARCHAR(10),
                strasse VARCHAR(100) DEFAULT NULL,
                hausnummer VARCHAR(10) DEFAULT NULL,
                ort_id INT DEFAULT NULL,
                ressort_id INT DEFAULT NULL,
                rollen_id INT DEFAULT NULL,
                PRIMARY KEY (id)
            ) ENGINE=InnoDB DEFAULT CHARSET=UTF8
        """)

        # SQL-Befehl für Inserts
        insert_query = """
            INSERT INTO mitarbeiter (personalnummer, vorname, nachname, geburtsdatum,
                                     strasse, hausnummer, ort_id, ressort_id, rollen_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        # Transaktion starten
        connection.start_transaction()

        try:
            # Datensätze einfügen
            cursor.execute(insert_query, ('4711', 'Albrecht', 'Achilles', '1962-03-15',
                                          'Kennedy-Allee', '120', 1, 1, 1))
            cursor.execute(insert_query, ('4712', 'Thomas', 'Rittmann', '1964-09-15',
                                          'Bergstrasse', '12', 1, 1, 1))
            cursor.execute(insert_query, ('4713', 'Henriette', 'Groß', '1979-06-16',
                                          'Berlinerstrasse', '60A', 1, 1, 1))
            cursor.execute(insert_query, ('4714', 'Jessica', 'Meyer', '1984-05-15',
                                          'Goethestrasse', '9', 1, 1, 1))

            # Änderungen übernehmen
            connection.commit()
            print("Transaktion erfolgreich durchgeführt.")

        except Error as e:
            # Bei Fehlern zurückrollen
            connection.rollback()
            print(f"Fehler beim Einfügen der Daten, Änderungen zurückgerollt: {e}")

    except Error as e:
        print(f"Fehler bei der Erstellung der Datenbank oder Tabelle: {e}")
        connection.rollback()

    finally:
        # Ressourcen schließen
        cursor.close()
        connection.close()
        print("Datenbankverbindung geschlossen.")


def main():
    create_and_insert()


if __name__ == "__main__":
    main()
