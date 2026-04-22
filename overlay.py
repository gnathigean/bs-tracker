import tkinter as tk
from threading import Thread
import os

# Se for Windows, importamos ferramentas para Click-through e Always on Top avançado
if os.name == 'nt':
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    GWL_EXSTYLE = -20
    WS_EX_LAYERED = 0x80000
    WS_EX_TRANSPARENT = 0x20
    LWA_COLORKEY = 0x00000001

class StatsOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("BS-Counter Overlay")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        
        # Geometria e Cor de Fundo (Preto será nossa cor transparente se usarmos ColorKey)
        screen_width = self.root.winfo_screenwidth()
        self.root.geometry(f"220x150+{screen_width - 240}+50")
        self.root.configure(bg='#1a1a1a') # Cinza escuro para o fundo "fumaça"

        # Aplicar efeitos específicos do Windows
        self._apply_windows_styles()

        # Layout Premium
        self.header = tk.Label(self.root, text="BLOOD STRIKE STATS", 
                              font=("Impact", 12), fg="#ffcc00", bg="#1a1a1a")
        self.header.pack(pady=5)

        # Container para os números
        self.stats_frame = tk.Frame(self.root, bg="#1a1a1a")
        self.stats_frame.pack(expand=True)

        self.lbl_kills = self._create_stat_label("KILLS: 0", "white")
        self.lbl_hs = self._create_stat_label("HEADSHOTS: 0", "#ff6600")
        self.lbl_deaths = self._create_stat_label("MORTES: 0", "#ff3333")
        
        # Novas Métricas
        self.lbl_kd = self._create_stat_label("K/D: 0.0", "#44ff44")
        self.lbl_hs_rate = self._create_stat_label("HS RATE: 0%", "#00ccff")

        # Separador
        tk.Frame(self.root, height=2, bg="#ffcc00", bd=0).pack(fill='x', side='bottom')

    def _create_stat_label(self, text, color):
        lbl = tk.Label(self.stats_frame, text=text, 
                      font=("Arial", 11, "bold"), fg=color, bg="#1a1a1a")
        lbl.pack(anchor='w', padx=20)
        return lbl

    def _apply_windows_styles(self):
        """Aplica estilos de janela específicos para Windows (Click-through e Transparência)."""
        if os.name == 'nt':
            try:
                # Pega o handle da janela (HWND)
                hwnd = user32.GetParent(self.root.winfo_id())
                
                # Estilo Estendido: Layered e Transparent (Click-through)
                style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
                user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_LAYERED | WS_EX_TRANSPARENT)
                
                # Opcional: Tornar uma cor específica totalmente transparente
                # user32.SetLayeredWindowAttributes(hwnd, 0x1a1a1a, 0, LWA_COLORKEY)
                
                # Garantir Topmost absoluto
                self.root.attributes("-alpha", 0.85) # Opacidade geral
            except Exception as e:
                print(f"[Overlay] Erro ao aplicar estilos Windows: {e}")

    def update_stats(self, stats):
        """Atualiza todos os campos do HUD."""
        self.lbl_kills.config(text=f"KILLS: {stats['kills']}")
        self.lbl_hs.config(text=f"HEADSHOTS: {stats['headshots']}")
        self.lbl_deaths.config(text=f"MORTES: {stats['deaths']}")
        self.lbl_kd.config(text=f"K/D: {stats['kd']}")
        self.lbl_hs_rate.config(text=f"HS RATE: {stats['hs_rate']}%")

    def run(self):
        self.root.mainloop()

def start_overlay():
    overlay = StatsOverlay()
    thread = Thread(target=overlay.run, daemon=True)
    thread.start()
    return overlay

if __name__ == "__main__":
    o = StatsOverlay()
    o.run()
