from Uebungen.Fahrzeug import Fahrzeug


class PKW(Fahrzeug):
    def __init__(self, hersteller, modell, baujahr, farbe,
                 leistung, verbrauch, kmstand):
        super().__init__(hersteller, modell, baujahr, farbe)
        self.leistung = leistung
        self.verbrauch = verbrauch
        self.kmstand = kmstand

    def verfuegbar(self):
        print(self.hersteller, self.modell, 'ist verfügbar')
