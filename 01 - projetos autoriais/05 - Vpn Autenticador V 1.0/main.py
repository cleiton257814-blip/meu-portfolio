# main.py

import tkinter as tk
from tkinter import scrolledtext, messagebox
from vpn import MikrotikVPN
import threading
import datetime
import traceback


class VPNApp:

    def __init__(self, root):

        self.root = root
        self.root.title("VPN AUTENTIC")
        self.root.geometry("450x300")
        self.root.resizable(False, False)

        self.vpn = MikrotikVPN()


        # ======================
        # Título
        # ======================

        title = tk.Label(
            root,
            text="Gerenciador VPN L2TP/IPsec MikroTik",
            font=("Arial", 16, "bold")
        )

        title.pack(pady=10)



        # ======================
        # Botões
        # ======================

        frame = tk.Frame(root)
        frame.pack(pady=10)



        self.btn_install = tk.Button(
            frame,
            text="Instalar VPN",
            width=18,
            height=2,
            command=self.install
        )

        self.btn_install.grid(
            row=0,
            column=0,
            padx=5,
            pady=5
        )



        self.btn_connect = tk.Button(
            frame,
            text="Conectar",
            width=18,
            height=2,
            command=self.connect
        )

        self.btn_connect.grid(
            row=0,
            column=1,
            padx=5,
            pady=5
        )



        self.btn_disconnect = tk.Button(
            frame,
            text="Desconectar",
            width=18,
            height=2,
            command=self.disconnect
        )

        self.btn_disconnect.grid(
            row=1,
            column=0,
            padx=5,
            pady=5
        )



        self.btn_status = tk.Button(
            frame,
            text="Ver Status",
            width=18,
            height=2,
            command=self.status
        )

        self.btn_status.grid(
            row=1,
            column=1,
            padx=5,
            pady=5
        )



        self.btn_log = tk.Button(
            frame,
            text="Ver Log",
            width=18,
            height=2,
            command=self.show_log
        )

        self.btn_log.grid(
            row=2,
            column=0,
            padx=5,
            pady=5
        )



        # ======================
        # Caixa de Log
        # ======================

        self.log_box = scrolledtext.ScrolledText(
            root,
            width=75,
            height=15
        )

        self.log_box.pack(
            padx=10,
            pady=10
        )


        self.write_log("Sistema iniciado.")



    # ======================
    # LOG
    # ======================

    def write_log(self, msg):

        hora = datetime.datetime.now().strftime(
            "%H:%M:%S"
        )

        texto = f"[{hora}] {msg}\n"

        self.log_box.insert(
            tk.END,
            texto
        )

        self.log_box.see(
            tk.END
        )


    # ======================
    # EXECUÇÃO EM THREAD
    # ======================

    def run_thread(self, func):

        thread = threading.Thread(
            target=func
        )

        thread.start()



    # ======================
    # AÇÕES
    # ======================

    def install(self):

        def action():

            try:

                self.write_log("Instalando VPN...")
                
                # Executa. Se der erro físico/código, vai direto para o except.
                self.vpn.install() 

                # Se chegou nesta linha sem disparar exceção, deu certo!
                self.write_log("VPN instalada com sucesso.")

            except Exception:
                self.write_log(traceback.format_exc())


        self.run_thread(action)



    def connect(self):

        def action():

            try:

                self.write_log(
                    "Conectando VPN..."
                )


                if self.vpn.connect():

                    self.write_log(
                        "VPN conectada."
                    )

                else:

                    self.write_log(
                        "Erro ao conectar."
                    )


            except Exception:

                self.write_log(
                    traceback.format_exc()
                )


        self.run_thread(action)




    def disconnect(self):

        def action():

            try:

                self.write_log(
                    "Desconectando VPN..."
                )


                if self.vpn.disconnect():

                    self.write_log(
                        "VPN desconectada."
                    )

                else:

                    self.write_log(
                        "Erro ao desconectar."
                    )


            except Exception:

                self.write_log(
                    traceback.format_exc()
                )


        self.run_thread(action)




    def status(self):

        try:

            self.write_log(
                "Consultando status..."
            )

            status = self.vpn.status()

            self.write_log(
                status
            )


        except Exception:

            self.write_log(
                traceback.format_exc()
            )



    def show_log(self):

        messagebox.showinfo(
            "Log",
            self.log_box.get(
                "1.0",
                tk.END
            )
        )



# ======================
# START
# ======================


if __name__ == "__main__":

    root = tk.Tk()

    app = VPNApp(
        root
    )

    root.mainloop()