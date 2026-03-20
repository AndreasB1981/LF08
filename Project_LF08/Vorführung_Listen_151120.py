liste = [1, 2, 3, 4, [10, 20]]
t = [22,33,44]

print(liste[0])
print(liste[1+2])
print(liste[-1])
print(liste[-2])

print("Dienstag"[2])
print()
print(["Onkel","Tante"][-1])

for c in 'Sonne':
    print(c)
# liste = [1, 2, 3, 4, [10, 20]]
# t = [22,33,44]
print(3 in liste)
print(6 not in liste)
print(liste + t)
print ("Hallo")
print (liste * 3)
print (2 * liste)
print(liste[2])
#print(liste[i:j])
# ein Ausschnitt von der liste
# von i-ten bis zum j-ten Element (jedoch nicht einschliesslich)

print(len(liste))
# liste.remove(0)
del liste[0]
print(liste)
print(len(liste))


print("Schleife 1")
for i in 2, 3, 6.5, -7:
    print(i)

print("Schleife 2")
for i in range(3,12,4):
    print(i)

print("Schleife 3")
for i in range(-3,14,4):
      print(i)

print("Schleife 4")
for i in range(3,-11,-3):
      print(i)