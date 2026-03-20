import dataclasses
from projekts_unterricht.fahrzeug_klassen.PKW import PKW

@dataclasses
class SUV(PKW):
    hersteller: str
    modell: int
    baujahr: int
    farbe: str
    leistung: int
    verbrauch: int
    kmStand: int