from Uebungen.PKW import PKW


class Limousine(PKW):
    def __init__(self, hersteller,modell, baujahr, farbe, leistung, verbrauch, kmstand):
        super().__init__(hersteller, modell, baujahr, farbe, leistung, verbrauch, kmstand)