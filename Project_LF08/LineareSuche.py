
def finde_element(feld, element):
    pos = 0
    gefunden = False
    while not gefunden and pos < len(feld):
        if feld[pos] == element:
            gefunden = True
        else:
            pos += 1
    if gefunden:
        return pos
    else:
        return -1

def main():
    feld = [100, 200, 500, 1000, 600, 444, 567, 699669, 999, 12, 19, 30, 3555]
    element = 699669
    pos = finde_element(feld, element)
    print(pos)


if __name__ == "__main__":
    main()
