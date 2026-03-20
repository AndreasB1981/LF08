from email.errors import MessageError
from tkinter import messagebox, END
from mysql.connector import Error
from Projektverwaltung import MitarbeiterDAO
from Projektverwaltung.Mitarbeiter import Mitarbeiter


# --------------------------- #
def neue_ma():
# --------------------------- #
    pnr_text = ef_pnr.get().strip()
    if not eingabe_ok(pnr_text):
        return

    mitarbeiter = Mitarbeiter(
        personalnummer=ef_pnr.get(),
        nachname=ef_nachname.get(),
        vorname=ef_vorname.get(),
        strasse=ef_strasse.get(),
        hausnummer=ef_hausnr.get(),
        ort_id=int(ef_ort.get()),
        ressort_id=int(ef_ressort.get()),
        geburtsdatum=ef_gebdat.get(),
        rollen_id=int(ef_rolle.get())
    )
    ok, err = MitarbeiterDAO.save_ma(mitarbeiter)
    if not ok:
        messagebox.showerror("Fehler", err)
    else:
        messagebox.showinfo("Erfolg", "Gespeichert!")


# ----------------------------------- #
def loesche_ma():
# ----------------------------------- #
    pnr_text = ef_pnr.get().strip()
    if not eingabe_ok(pnr_text):
        return

    ok = messagebox.askyesno(
        'Warnung',
        f'Wollen Sie wirklich den Datensatz mit der Personalnummer {pnr_text} löschen?'
    )
    if not ok:
        return

    ok, err = MitarbeiterDAO.loesche_ma(int(pnr_text))

    if not ok:
        messagebox.showerror("Fehler", f"Fehler beim Löschen: {err}")
        return

    messagebox.showinfo("Information", f"Mitarbeiter {pnr_text} wurde gelöscht.")
    eintraege_leeren()


# ---------------------------- #
def zeige_ma():
    pnr_text = ef_pnr.get()
    if not eingabe_ok(pnr_text):
        return

    try:
        pnr = int(pnr_text)

        m, err = MitarbeiterDAO.leseMA(pnr)   # <--- NUR das angepasst

        if err:                                # <--- minimal notwendige Ergänzung
            messagebox.showerror("Fehler", err)
            return

        if m is None:
            messagebox.showerror("Fehler", f"Mitarbeiter mit Personalnummer {pnr} nicht gefunden.")
            return

        eintraege_leeren()
        ef_pnr.insert(0, m.personalnummer)
        ef_nachname.insert(0, m.nachname)
        ef_vorname.insert(0, m.vorname)
        ef_strasse.insert(0, m.strasse)
        ef_hausnr.insert(0, m.hausnummer)
        ef_ort.insert(0, m.ort_id)
        ef_ressort.insert(0, m.ressort_id)
        ef_gebdat.insert(0, m.geburtsdatum)
        ef_rolle.insert(0, m.rollen_id)

    except Error as e:
        messagebox.showerror("Fehler", "Mitarbeiter nicht gefunden! --> " + str(e))


# ----------------------- #
def eintraege_leeren():
# ----------------------- #
    for e in [ef_pnr, ef_nachname, ef_vorname, ef_strasse, ef_hausnr, ef_ort, ef_ressort,
                  ef_gebdat, ef_rolle]:
        e.delete(0, END)

# ----------------------- #
def close():
    window.destroy()

# ----------------------- #
def eingabe_ok(pnr_text):
    pnr_text = pnr_text.strip()

    if not pnr_text:
        messagebox.showwarning("Warnung", "Bitte eine Personalnummer eingeben.")
        return False

    try:
        int(pnr_text)
    except ValueError:
        messagebox.showwarning("Warnung", "Bitte nur ganze Zahlen als Personalnummer eingeben.")
        return False

    return True



import tkinter as tk

# --------------------------------- #
# Tkinter-Definitionen (Frontend)
# --------------------------------- #
window = tk.Tk()
window.title("Mitarbeiterverwaltung")
window.geometry("400x350")
window.configure(bg="#e1f1e1")
window.resizable(False, False)

# ---------------------------------
# Eingabefelder
tk.Label(window, text="Personalnummer:", bg="#e1f1e1").place(x=20, y=20)
ef_pnr = tk.Entry(window, width=30, background='#e2e2e2')
ef_pnr.place(x=150, y=20)

tk.Label(window, text="Nachname:", bg="#e1f1e1").place(x=20, y=50)
ef_nachname = tk.Entry(window, width=30)
ef_nachname.place(x=150, y=50)

tk.Label(window, text="Vorname:", bg="#e1f1e1").place(x=20, y=80)
ef_vorname = tk.Entry(window, width=30)
ef_vorname.place(x=150, y=80)

tk.Label(window, text="Straße:", bg="#e1f1e1").place(x=20, y=110)
ef_strasse = tk.Entry(window, width=30)
ef_strasse.place(x=150, y=110)

tk.Label(window, text="Hausnummer:", bg="#e1f1e1").place(x=20, y=140)
ef_hausnr = tk.Entry(window, width=30)
ef_hausnr.place(x=150, y=140)

tk.Label(window, text="Ort:", bg="#e1f1e1").place(x=20, y=170)
ef_ort = tk.Entry(window, width=30)
ef_ort.place(x=150, y=170)

tk.Label(window, text="Ressort:", bg="#e1f1e1").place(x=20, y=200)
ef_ressort = tk.Entry(window, width=30)
ef_ressort.place(x=150, y=200)

tk.Label(window, text="Geburtsdatum:", bg="#e1f1e1").place(x=20, y=230)
ef_gebdat = tk.Entry(window, width=30)
ef_gebdat.place(x=150, y=230)

tk.Label(window, text="Rolle:", bg="#e1f1e1").place(x=20, y=260)
ef_rolle = tk.Entry(window, width=30)
ef_rolle.place(x=150, y=260)

# ---------------------------------
# Buttons
button_width = 8  # alle gleich breit

btn_hinzufuegen = tk.Button(window, text="add", width=button_width, command=neue_ma)
btn_hinzufuegen.place(x=20, y=300)

btn_anzeigen = tk.Button(window, text="find", width=button_width, command=zeige_ma)
btn_anzeigen.place(x=90, y=300)

btn_loeschen = tk.Button(window, text="delete", width=button_width, command=loesche_ma)
btn_loeschen.place(x=160, y=300)

btn_leeren = tk.Button(window, text="clear", width=button_width, command=eintraege_leeren)
btn_leeren.place(x=230, y=300)

btn_close = tk.Button(window, text="close", width=button_width, command=close)
btn_close.place(x=300, y=300)

# ---------------------------------
window.mainloop()




""" 
# Kürzere Version für später ----
# ---------------------------------
# Tkinter-Definitionen (Frontend)

window = tkinter.Tk()
window.title("Mitarbeiterverwaltung")
window.geometry("400x400")
window.configure(bg="#e1f1e1")
window.resizable(False,False)

labels = ["Personalnummer", "Nachname", "Vorname", "Straße", "Hausnummer", "Ort", "Ressort", "Geburtsdatum", "Rolle"]
entries = []

for i, text in enumerate(labels):
    label = tkinter.Label(window, text=text + ":", bg="#e1f1e1")
    label.place(x=20, y=20 + i * 30)
    entry = tkinter.Entry(window, width=30)
    entry.place(x=150, y=20 + i * 30)
    entries.append(entry)

(ef_pnr, ef_nachname, ef_vorname, ef_strasse,
 ef_hausnr, ef_ort, ef_ressort, ef_gebdat, ef_rolle) = entries

btn_hinzufuegen = tkinter.Button(window, text="add", width=5, height=1,font='Arial', command=neue_ma)
btn_hinzufuegen.place(x=50, y=300)

btn_anzeigen = tkinter.Button(window, text="find", width=5, height=1,font='Arial',command=zeige_ma)
btn_anzeigen.place(x=110, y=300)

btn_loeschen = tkinter.Button(window, text="delete", width=5, height=1,font='Arial', command=loesche_ma)
btn_loeschen.place(x=170, y=300)

btn_leeren = tkinter.Button(window, text="clear", width=5, height=1,font='Arial',command=eintraege_leeren)
btn_leeren.place(x=230, y=300)

btn_leeren = tkinter.Button(window, text="close", width=5, height=1,font='Arial', command= close)
btn_leeren.place(x=290, y=300)
window.mainloop()
"""