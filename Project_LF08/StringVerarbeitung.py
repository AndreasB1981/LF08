tx = "  #Hallo Welt#  "
tx = tx.strip()

# if tx.__contains__('#'):
#    tx = tx.strip("#")

tx = tx.strip('#')

print(tx)           # gibt aus "Hallo Welt" aus
print(tx.upper())   # wandelt in Großbuchstaben um
print(tx.lower())   # wandelt in kleinbuchstaben um
print("----------")

print(tx[0:7])      # gibt die Stelle 0 bis 6 aus
print(tx[2:7])      # gibt die Stelle 3 bis 6 aus
print(tx[:7])       # gibt die Stelle 0 bis 6 aus
print(tx[2:])       # gibt ab der Stelle 3 alles aus
print(tx[1])        # gibt die Stelle 2 aus
print(tx[1:-2])     # gibt ab der 2 bis stelle ende-3 aus
print(tx[2:7:2])
'''
        start-Index : (inklusive)
        stop-Index:   (exklusive)
        step-Angabe:  Schrittweite 
'''
s = slice(2,7,2)   # ähnlich wie tx[2:7:2]
print(tx[s])       # gibt von der Stelle 3 bis Stelle 6 aus ignoriert aber jeder 2. Stelle

print(tx)
print(tx[::-1])    # Ausgabe: tleW ollaH  (rückwärts)

# Aufgabe: bereinigen Sie tx2 so, dass nur 'Hello Welt' übrig bleibt
tx2 = '# ## Hallo #Welt # #'

''' 
if '#' in tx2:
    tx2 = tx2.replace('#','')
tx2 = tx2.strip()
print(tx2)
'''