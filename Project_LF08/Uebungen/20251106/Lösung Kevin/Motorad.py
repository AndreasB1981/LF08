import dataclasses

from projekts_unterricht.fahrzeug_klassen.Fahrzeug import Fahrzeug

@dataclasses
class Motorad(Fahrzeug):
    hersteller: str
    modell: int
    baujahr: int
    farbe: str
    leistung: int
    verbrauch: int
    kmStand: int