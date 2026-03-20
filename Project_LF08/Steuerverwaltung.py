# -------------------------------------
#             Unterprogramme
# -------------------------------------

def check_login():
    print(ef_userid.get())
    print(ef_pw.get())


def check_close():
    window.destroy()


# -------------------------------------
#             Hauptprogramm
# -------------------------------------
'''
    window / Fenster = Container für verschiedene Fensterelemente (widget)
    Widget = Bauelemente (Schaltfläche, eingabefeld, label, DropdownListbox
             checkbox, radiobutton
'''
from tkinter import *

window =Tk()
window.geometry('400x400')
window.title('Steuerverwaltung')
window.resizable(width=False, height= False)
window.config(background= '#FDD9D5')

lb_userid = Label(window,
                  text= 'Userid:',
                  font=('Lato',14, 'bold'),
                  background='#FDD9D5')
lb_userid.place(x=20, y=50) # positioniere mein Label auf dem Fenster
#lb_userid.pack()

ef_userid = Entry(window,
              width=20,
              background='#ffffff',
              font=('Lato',14))
ef_userid.place(x=150, y=50)


lb_pw = Label(window,
                  text= 'password:',
                  background='#FDD9D5',
                  font=('Lato',14, 'bold'))
lb_pw.place(x=20, y=100) # positioniere mein Label auf dem Fenster


ef_pw = Entry(window,
              width=20,
              background='#ffffff',
              font=('Lato',14, 'bold'),
              show='*')
ef_pw.place(x=150, y=100)

'''
Buttons / Schaltflächen: sind sensible flächen, die ein Ereignis
auslösen, sobald man sie angeklickt hat. 
Einfacher: Klickt man Sie an, so wird eine Methode im Programm ausgeführt.
'''

btn_login = Button(window,
                   text='Login',
                   command=check_login,
                   width= 10
                   )
btn_login.place(x=150, y=200)


btn_close = Button(window,
                   text='Close',
                   command=check_close,
                   width= 10
                   )
btn_close.place(x=250, y=200)


lb_status = Label(window,
                  text='Status:',
                  font=('Lato', 8),
                  width= 80,
                  background='#ff6600',
                  anchor='w'
                  )
lb_status.place(x=0,y=380)


window.mainloop()
