class Fahrzeug:
    def __init__(self, hersteller, modell, baujahr, farbe):
        self.hersteller = hersteller
        self.modell = modell
        self.baujahr = baujahr
        self.farbe = farbe

    def starten(self):
        print(self.hersteller, self.modell, "ist gestartet")
    def parke(self):
        print(self.hersteller, self.modell, "ist gestartet")