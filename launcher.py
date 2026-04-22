import tkinter as tk
from tkinter import messagebox
import threading
import os
import subprocess
from main import run_tracker_loop

class BS_Launcher:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("BS-Counter Launcher")
        self.root.geometry("400x300")
        self.root.configure(bg="#121212")
        self.is_running = False
        
        # UI Elements
        self.lbl_title = tk.Label(self.root, text="BLOOD STRIKE TRACKER", 
                                 font=("Arial", 16, "bold"), fg="#ffcc00", bg="#121212")
        self.lbl_title.pack(pady=20)

        self.btn_start = tk.Button(self.root, text="INICIAR TRACKER", command=self.toggle_tracker,
                                  font=("Arial", 12, "bold"), bg="#ffcc00", fg="#000",
                                  width=20, height=2, bd=0)
        self.btn_start.pack(pady=10)

        self.btn_assets = tk.Button(self.root, text="ABRIR PASTA ASSETS", command=self.open_assets,
                                   font=("Arial", 10), bg="#333", fg="white",
                                   width=20, bd=0)
        self.btn_assets.pack(pady=5)

        self.lbl_status = tk.Label(self.root, text="Status: Aguardando...", 
                                  font=("Arial", 10), fg="#888", bg="#121212")
        self.lbl_status.pack(pady=20)

    def toggle_tracker(self):
        if not self.is_running:
            self.is_running = True
            self.btn_start.config(text="PARAR TRACKER", bg="#ff3333")
            self.lbl_status.config(text="Status: Executando...", fg="#44ff44")
            
            # Inicia o loop em uma thread separada para não travar a interface
            self.thread = threading.Thread(target=self.start_main, daemon=True)
            self.thread.start()
        else:
            self.is_running = False
            self.btn_start.config(text="INICIAR TRACKER", bg="#ffcc00")
            self.lbl_status.config(text="Status: Parado", fg="#888")
            # Para encerrar o loop, o main.py precisará checar esse flag (is_running)

    def start_main(self):
        try:
            # Chama a função principal que agora chamaremos de run_tracker_loop
            # Passamos o objeto self para que o loop consiga checar is_running
            run_tracker_loop(self)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao iniciar o tracker: {e}")
            self.is_running = False
            self.btn_start.config(text="INICIAR TRACKER", bg="#ffcc00")

    def open_assets(self):
        path = os.path.join(os.getcwd(), "assets")
        if os.name == 'nt': # Windows
            os.startfile(path)
        elif os.name == 'posix': # Linux / Mac
            subprocess.Popen(['xdg-open', path])

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    launcher = BS_Launcher()
    launcher.run()
