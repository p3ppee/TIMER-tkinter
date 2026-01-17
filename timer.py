import tkinter as tk
import time
import winsound
    

root = tk.Tk()
root.title("TIMER")
root.geometry("300x200")

#testo introduttivo
testo_1 = tk.Label(
    root,
    text = "TIMER by p3ppe!",
    font = ("Arial", 25)
)
testo_1.pack()

#text box in cui si inserisce i minuti desiderati del timer, si inviano con il bottone sottostante.
input_utente = tk.Text(
    root,
    font = ("Arial", 20),
    height = "1",
    width = "9"
)
input_utente.pack()

def avvio_funzioni():
    start_timer(),
    

#funzione che gestisce l'input per il timer lo converte in secondi
def start_timer():
    try:
        minuti = int(input_utente.get("1.0", tk.END))
        print(minuti)
        global avviso
        avviso = tk.Label(root)
        global tempo_timer
        tempo_timer = minuti * 60
        timer_peppe()
    except ValueError:
        avviso = tk.Label(
            root,
            text = "Inserisci un numero valido!",
            font = ("Arial", 12),
            foreground = "Red"
        )
        avviso.pack()
        print("Inserisci un numero valido.")
        return
    
    
def fine():
    inizio_timer.pack_forget()
    testo_fine = tk.Label(
        popup,
        text = "Il timer è scaduto",
        font = ("Arial", 15)
    )
    testo_fine.pack()
    winsound.Beep(1000, 800)  # Frequenza 1000 Hz per 800 ms

def timer_peppe():
    global popup
    popup = tk.Toplevel(root)
    popup.title("TIMER")
    popup.geometry("300x100")
    avviso.pack_forget()
    global inizio_timer
    inizio_timer = tk.Label(
        popup,
        text = f"Il timer di {tempo_timer} secondi è iniziato!",
        font = ("Arial", 15) 
    )
    inizio_timer.pack()
    popup.after(tempo_timer*1000, fine)
    
    
    



pulsante_invio = tk.Button(
    root,
    text = "INVIA!",
    font = ("Arial", 15),
    height = "3",
    command = avvio_funzioni
     
)
pulsante_invio.pack()


#si apre un popup nuovo con il timer e fa un rumore quando finisce

root.mainloop()