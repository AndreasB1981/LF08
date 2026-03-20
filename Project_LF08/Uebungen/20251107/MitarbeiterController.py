import tkinter as tk
from tkinter import messagebox, END
from Mitarbeiter import Mitarbeiter
from DB_Handler import DBHandler

class MitarbeiterController:
    def __init__(self):
        self.db = DBHandler()  # DB-Handler integrieren
        self.window = tk.Tk()
        self.window.title("Mitarbeiter")
        self.window.geometry("400x800")
        self.window.configure(bg="#e1f1e1")

        # Labels und Entries als Instanzvariablen definieren
        self.ef_personal_nummer = self.create_entry("Personalnummer:", 20, 20)
        self.ef_nach_name = self.create_entry("Nachname:", 20, 50)
        self.ef_vorname = self.create_entry("Vorname:", 20, 80)
        self.ef_strasse = self.create_entry("Straße:", 20, 110)  # Fix: "Straße" statt "Stra0e"
        self.ef_hausnummer = self.create_entry("Hausnummer:", 20, 140)
        self.ef_ort = self.create_entry("Ort:", 20, 170)
        self.ef_ressort = self.create_entry("Ressort:", 20, 200)
        self.ef_geburtstag = self.create_entry("Geburtsdatum:", 20, 230)
        self.ef_rolle = self.create_entry("Rolle:", 20, 260)

        # Buttons
        self.btn_hinzufuegen = tk.Button(self.window, text="add", width=8, command=self.neue_ma)
        self.btn_hinzufuegen.place(x=20, y=300)

        self.btn_find = tk.Button(self.window, text="find", width=8, command=self.zeige_ma)
        self.btn_find.place(x=90, y=300)

        self.btn_delete = tk.Button(self.window, text="delete", width=8, command=self.delete_ma)
        self.btn_delete.place(x=160, y=300)

        self.btn_clear = tk.Button(self.window, text="clear", width=8, command=self.clear_ma)
        self.btn_clear.place(x=230, y=300)

        self.btn_close = tk.Button(self.window, text="close", width=8, command=self.close_ma)
        self.btn_close.place(x=300, y=300)

        self.window.mainloop()

    def create_entry(self, label_text, x, y):
        tk.Label(self.window, text=label_text, bg="#e1f1e1").place(x=x, y=y)
        entry = tk.Entry(self.window, width=30, background="#e2e2e2")
        entry.place(x=150, y=y)
        return entry

    def neue_ma(self):
        # Neuen Mitarbeiter hinzufügen
        try:
            m = Mitarbeiter(
                self.ef_personal_nummer.get(),
                self.ef_nach_name.get(),
                self.ef_vorname.get(),
                self.ef_strasse.get(),
                self.ef_hausnummer.get(),
                self.ef_ort.get(),
                self.ef_ressort.get(),
                self.ef_geburtstag.get(),
                self.ef_rolle.get()
            )
            self.db.insert_mitarbeiter(m)
            messagebox.showinfo("Erfolg", "Mitarbeiter hinzugefügt!")
            self.clear_ma()
        except Exception as e:
            messagebox.showerror("Fehler", f"Fehler beim Hinzufügen: {e}")

    def zeige_ma(self):
        # Mitarbeiter nach Personalnummer finden und alle Felder füllen (mit aktuellen DB-Spalten)
        pnr = self.ef_personal_nummer.get()
        if not pnr:
            messagebox.showwarning("Warnung", "Bitte Personalnummer eingeben!")
            return
        mitarbeiter = self.db.get_mitarbeiter_by_pnr(pnr)
        if mitarbeiter:
            self.ef_nach_name.delete(0, END)
            self.ef_nach_name.insert(0, mitarbeiter['nachname'])
            self.ef_vorname.delete(0, END)
            self.ef_vorname.insert(0, mitarbeiter['vorname'])
            self.ef_strasse.delete(0, END)
            self.ef_strasse.insert(0, mitarbeiter['strasse'])
            self.ef_hausnummer.delete(0, END)
            self.ef_hausnummer.insert(0, mitarbeiter['hausnummer'])
            self.ef_ort.delete(0, END)
            self.ef_ort.insert(0, str(mitarbeiter['ort_id']))  # IDs als Strings casten
            self.ef_ressort.delete(0, END)
            self.ef_ressort.insert(0, str(mitarbeiter['ressort_id']))
            self.ef_geburtstag.delete(0, END)
            self.ef_geburtstag.insert(0, mitarbeiter['geburtsdatum'])
            self.ef_rolle.delete(0, END)
            self.ef_rolle.insert(0, str(mitarbeiter['rollen_id']))
            messagebox.showinfo("Gefunden", "Mitarbeiter geladen!")
        else:
            messagebox.showwarning("Nicht gefunden", "Mitarbeiter nicht gefunden!")

    def delete_ma(self):
        # Mitarbeiter löschen
        pnr = self.ef_personal_nummer.get()
        if not pnr:
            messagebox.showwarning("Warnung", "Bitte Personalnummer eingeben!")
            return
        self.db.delete_mitarbeiter(pnr)
        messagebox.showinfo("Erfolg", "Mitarbeiter gelöscht!")
        self.clear_ma()

    def clear_ma(self):
        # Alle Felder leeren
        self.ef_personal_nummer.delete(0, END)
        self.ef_nach_name.delete(0, END)
        self.ef_vorname.delete(0, END)
        self.ef_strasse.delete(0, END)
        self.ef_hausnummer.delete(0, END)
        self.ef_ort.delete(0, END)
        self.ef_ressort.delete(0, END)
        self.ef_geburtstag.delete(0, END)
        self.ef_rolle.delete(0, END)

    def close_ma(self):
        # Fenster schließen und DB-Verbindung beenden
        self.db.close()
        self.window.destroy()

# GUI starten
if __name__ == "__main__":
    MitarbeiterController()