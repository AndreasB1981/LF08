from Uebungen.Fahrzeug import Fahrzeug


class Motorrad(Fahrzeug):
    def __init__(self, hersteller, modell, baujahr, farbe):
        super().__init__(hersteller, modell, baujahr, farbe)