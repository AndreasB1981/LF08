from projekts_unterricht.fahrzeug_klassen.Fahrzeug import Fahrzeug


class LKW(Fahrzeug):
    def __init__(self, hersteller, modell, baujahr, farbe, gewicht, laenge ):
        super().__init__(hersteller, modell, baujahr, farbe )
        self.__gewicht = gewicht
        self.__laenge = laenge



    def getGewicht(self):
        return self.__gewicht

    def getLaenge(self):
        return self.__laenge
