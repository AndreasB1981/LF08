# Methode für binäre eines Listenelements

def binaere_suche(liste, element):
    low = 0
    high = len(liste) - 1
    while low <= high:

        mitte = (low + high) // 2
        if liste[mitte] == element:
            print(mitte)
            return

        elif liste[mitte] < element:
            low = mitte + 1
        else:
            high = mitte - 1

    print("Element nicht gefunden")

def main():
    # Beispielaufruf der Funktion
    liste = [12, 19, 30, 100, 200, 444, 500, 567, 600, 999, 1000, 3555]
    element = 444
    binaere_suche(liste, element)

if __name__ == "__main__":
    main()