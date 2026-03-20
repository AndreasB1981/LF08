# print("Wie heißen Sie bitte?")
# eingabe = " "
# eingabe = input()
# print("Hallo "+ eingabe + "! Ich bin Dein KI-Assistent, was kann ich für Dich tun?")

# eingabe = input("Wie heißen Sie bitte?")
# print("Hallo "+ eingabe + "! Ich bin Dein KI-Assistent, was kann ich für Dich tun?")

zahl1 = int(input("Bitte gib eine Zahl ein:"))
zahl2 = int(input("Bitte gib eine Zahl ein:"))
operator = input("Bitte gib ein Operator ein:(+,-,/,*)")
if operator == "+":
    ergebnis = zahl1 + zahl2
    print("Ihr Ergebnis lautet: ",ergebnis)
else:
    if operator == "-":
        ergebnis = zahl1 - zahl2
        print("Ihr Ergebnis lautet: ", ergebnis)
    else:
        if operator == "/":
            ergebnis = zahl1 / zahl2
            print("Ihr Ergebnis lautet: ",ergebnis)
        else:
            if operator == "*":
                ergebnis = zahl1 * zahl2
                print("Ihr Ergebnis lautet: ",ergebnis)
            else:
            print("Das habe ich noch nicht gelernt!")
