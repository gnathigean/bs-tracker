import time
from config import DETECTION_COOLDOWN

class Tracker:
    def __init__(self):
        self.stats = {
            "kills": 0,
            "deaths": 0,
            "headshots": 0
        }
        self.last_detection = {
            "kill": 0,
            "death": 0,
            "headshot": 0
        }
        self.current_nick = "Desconhecido"

    def set_nick(self, nick):
        if nick and nick.strip():
            self.current_nick = nick.strip()
            print(f"[Tracker] Nick detectado: {self.current_nick}")

    def add_event(self, event_type):
        """Adiciona um evento estatístico respeitando o cooldown."""
        now = time.time()
        
        if event_type not in self.last_detection:
            return False
            
        if now - self.last_detection[event_type] > DETECTION_COOLDOWN:
            if event_type == "kill":
                self.stats["kills"] += 1
            elif event_type == "death":
                self.stats["deaths"] += 1
            elif event_type == "headshot":
                self.stats["headshots"] += 1
                # Nota: Em muitos trackers, um HS também conta como kill.
                # Se o ícone de HS aparecer sem o de Kill, contamos a kill aqui também?
                # Por segurança visual, vamos manter isolado e deixar o main.py tratar se houver ambos.
            
            self.last_detection[event_type] = now
            return True
            
        return False

    def get_kd(self):
        deaths = max(1, self.stats["deaths"])
        return round(self.stats["kills"] / deaths, 2)

    def get_hs_rate(self):
        kills = max(1, self.stats["kills"])
        rate = (self.stats["headshots"] / kills) * 100
        return round(min(100, rate), 1)

    def get_stats(self):
        stats = self.stats.copy()
        stats["kd"] = self.get_kd()
        stats["hs_rate"] = self.get_hs_rate()
        return stats
