from projekts_unterricht.fahrzeug_klassen.Fahrzeug import Fahrzeug


class PKW(Fahrzeug):
    def __init__(self, hersteller, modell, baujahr, farbe,
                 leistung, verbrauch, kmStand,
                 ):
        super().__init__(hersteller,modell,baujahr,farbe)
        self.leistung = leistung
        self.verbrauch = verbrauch
        self.kmStand = kmStand

    def verfuegbar(self):
        print(self.hersteller, self.modell, "ist verfuegbar")