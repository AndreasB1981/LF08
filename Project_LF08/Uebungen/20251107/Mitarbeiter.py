class Mitarbeiter:
    def __init__(self, personalnummer, nachname, vorname, straße="", hausnummer="", ort="", ressort="", geburtsdatum="", rolle=""):
        self.Personalnummer = personalnummer
        self.Nachname = nachname
        self.Vorname = vorname
        self.Straße = straße  # Fix: Straße statt straße für Konsistenz (aber dein Original ist okay)
        self.Hausnummer = hausnummer
        self.Ort = ort
        self.Ressort = ressort
        self.Geburtsdatum = geburtsdatum
        self.Rolle = rolle