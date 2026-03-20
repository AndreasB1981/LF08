def addition():
    zahl1 = float(input("Bitte erste Zahl eingeben: "))
    zahl2 = float(input("Bitte zweite Zahl eingeben: "))
    print(zahl1 + zahl2)

def subtraction():
    zahl1 = float(input("Bitte erste Zahl eingeben: "))
    zahl2 = float(input("Bitte zweite Zahl eingeben: "))
    print(zahl1 - zahl2)

def multiplication():
    zahl1 = float(input("Bitte erste Zahl eingeben: "))
    zahl2 = float(input("Bitte zweite Zahl eingeben: "))
    print(zahl1 * zahl2)

def division():
    zahl1 = float(input("Bitte erste Zahl eingeben: "))
    zahl2 = float(input("Bitte zweite Zahl eingeben: "))
    if zahl2 == 0:
        print("Division durch 0 nicht erlaubt")
        return None
    else:
        print(zahl1 / zahl2)

def exponent():
    zahl1 = float(input("Bitte Basis eingeben: "))
    zahl2 = float(input("Bitte Exponent eingeben: "))
    print(zahl1 ** zahl2)

def faculty():
    zahl1 = int(input("Bitte Zahl eingeben: "))
    print(compFact(zahl1))

def compFact(x):
    result = 1
    while x > 1:
        result *= x
        x -= 1
    return result

def interest_Rate():
    k0 = float(input("Bitte Anfangskapital eingeben: "))
    p = float(input("Bitte Zinssatz eingeben: "))
    n = int(input("Anzahl Perioden pro Jahr eingeben: "))
    t = int(input("Anzahl Jahre eingeben: "))
    r = p / 100
    kn = k0 * (1 + (r / n)) ** (n * t)
    zinsen = kn-k0
    return kn,zinsen

def probability():
    n = int(input("Bitte n eingeben: "))
    k = int(input("Bitte k eingeben: "))
    nz = compFact(n)
    kz = compFact(k) * compFact(n - k)
    nk = (nz / kz)
    print("Nk = ", nk)
    print("P = {0:.8f}%".format((1/nk)*100))

def euroJP():
    nz = compFact(50)
    kz = compFact(5) * compFact(45)
    nk = int((nz / kz))
    print("5 aus 50 Zahlen ergibt:", nk, "Möglichkeiten.")

    nz2 = compFact(10)
    kz2 = compFact(2) * compFact(8)
    nk2 = int((nz2 / kz2))
    print("2 aus 10 Zahlen ergibt:", nk2, "Möglichkeiten.")

    nkGesamt = (nk * nk2)
    print("Anzahl der Möglichkeiten insgesamt:", nkGesamt)
    print("P = {0:.8f}%".format((1/nkGesamt)*100))


def main():
    print("--------------------------")
    print("Taschenrechner Version 1.0")
    print("Bitte zuerst einen Operator wählen:")
    print("Mögliche Auswahl: +, -, *, /, !, **, nk, zz","ej")

    operatoren = ["+", "-", "*", "/", "!", "**", "nk", "zz","ej"]

    while True:
        operator = input("Bitte Operator auswählen: ").strip()
        if operator in operatoren:
            break
        else:
            print("Ungültige Auswahl")

    match operator:
        case "+":
            addition()
        case "-":
            subtraction()
        case "*":
            multiplication()
        case "/":
            division()
        case "!":
            faculty()
        case "**":
            exponent()
        case "nk":
            probability()
        case "zz":
            kn,zinsen = interest_Rate()
            print('Bezahlte Zinsen: {0:.2f} somit beträgt das Endkapital: {1:.2f}'.format(zinsen, kn))
        case "ej":
            euroJP()

if __name__ == "__main__":
    main()
