from Uebungen.LKW import LKW
from Uebungen.Limousine import Limousine
from Uebungen.Motorrad import Motorrad
from Uebungen.SUV import SUV

limousine1 = Limousine('Mercedes', 'S-Klasse',
           '2025-01-01', 'darkgrey', 300, 10, 8000)
limousine2 = Limousine('BMW', '323i',
           '2008-01-01', 'titangrau', 235, 11, 80000)
limousine3 = Limousine('Audi', 'A6',
           '2019-05-10', 'rot', 385, 9, 39000)

suv1 = SUV('VW', 'Touareg',
           '2024-04-19', 'midnight blue', 333, 8, 33000, 'AWD')
suv2 = SUV('BMW', 'X6',
           '2022-12-19', 'raceing green', 625, 14, 25000, 'AWD')

lkw1 = LKW('Scania', 'R730',
           '2018-07-04', 'schwarz', '22000', 18750)
lkw2 = LKW('Scania', 'R420',
           '2014-12-15', 'weiß', '20500', 12500)

motorrad1 = Motorrad('Ducati', 'Panigale',
                     '2022-03-21', 'raceingred')
motorrad2 = Motorrad('Kawasaki', 'Ninja ZX-10R',
                     '2024-08-12', 'Limegreen')


fahrzeugliste = []
fahrzeugliste.append(limousine1)
fahrzeugliste.append(limousine2)
fahrzeugliste.append(limousine3)
fahrzeugliste.append(suv1)
fahrzeugliste.append(suv2)
fahrzeugliste.append(lkw1)
fahrzeugliste.append(lkw2)
fahrzeugliste.append(motorrad1)
fahrzeugliste.append(motorrad2)

limousine1.starten()
limousine3.starten()
lkw1.starten()

# print('hallo')