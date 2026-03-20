from Uebungen.Fahrzeug import Fahrzeug
from Uebungen.PKW import PKW


class SUV(PKW):
    def __init__(self, hersteller,modell, baujahr, farbe, leistung, verbrauch, kmstand, allrad):
        super().__init__(hersteller, modell, baujahr, farbe, leistung, verbrauch, kmstand)
        self.allrad = allrad
