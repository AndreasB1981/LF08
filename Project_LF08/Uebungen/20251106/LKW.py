from Uebungen.Fahrzeug import Fahrzeug


class LKW(Fahrzeug):
    def __init__(self, hersteller, modell, baujahr, farbe, gewicht, laenge):
        super().__init__(hersteller, modell, baujahr, farbe)
        self.gewicht = gewicht
        self.laenge = laenge
