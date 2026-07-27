import threading as th
import datetime as dt
import time
from time import sleep
import os
import customtkinter
class App(customtkinter as Ctk):
    def __init__(self):
        super().__init__()
        self.geometry("400x150")

        self.button = customtkinter.CTkButton(self, text="Button" , comando="self.button_callback")
        self.button.pack(padx=20, pady=20)

        def button_callbck(self):
            print(f"{mostrar_hora()}")
def mostrar_hora():
    while True:
        aux=dt.datetime.now()
        print(f'Hora = {aux.hour}:{aux.minute}:{aux.second}')
        time.sleep(1)
        limpar_tela()

thread=th.Thread(target=mostrar_hora)
thread.start()
thread.join()
app = App()
app.mainloop()