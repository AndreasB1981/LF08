from projekts_unterricht.fahrzeug_klassen.PKW import PKW

pkw1 = PKW("Audi","A3","2013","rot", "180", "6,5","220000")
pkw2 = PKW("Mercedes","S-Klasse","2020","schwarz", "300", "12","14000")
pkw3 = PKW("BMW","323i","2011","schwarz", "211", "5","180000")


fahrzeugliste = []
fahrzeugliste.append(pkw1)
fahrzeugliste.append(pkw2)
fahrzeugliste.append(pkw3)

print(pkw1.starten())
print(pkw2.starten())
print(pkw3.starten())