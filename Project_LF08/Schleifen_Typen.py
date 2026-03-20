max = 3
i = 1
while True:
    print("Hallo ", i)
    i = i + 1
    if i > max:
        break

print("----------------------")
i = 1
while i < max:
    print("Guten Morgen ", i)
    i = i + 1

print("----------------------")

for j in range(0,max):
    print("Guten Morgen ", j)


print("-- for-schleife über Listen --")
namen = ["Anna", "Bernd", "Clara"]

for name in namen:
    print("Hallo", name)

print("-- for-schleife über Strings --")
for buchstabe in "Hallo":
    print(buchstabe)

print("-- for-schleife über Dictionaries --")
daten = {"Name": "Alex", "Alter": 25}
for key, value in daten.items():
    print(key, "=", value)