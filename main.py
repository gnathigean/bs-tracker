import time
import os
import psutil
from screen_capture import ScreenCapture
from vision import Vision
from tracker import Tracker
from overlay import start_overlay

def wait_for_game(process_name="BloodStrike.exe"):
    """Espera o processo do jogo ser iniciado."""
    print(f"[Standby] Aguardando inicializacão do {process_name}...")
    while True:
        for proc in psutil.process_iter(['name']):
            if proc.info['name'] == process_name:
                print(f"[Sucesso] {process_name} detectado!")
                return True
        time.sleep(3)

def run_tracker_loop(launcher=None):
    """Loop principal orquestrado com espera de jogo e auto-nick."""
    
    # 1. Espera pelo Jogo
    if not wait_for_game():
        return

    cap = ScreenCapture()
    vis = Vision()
    track = Tracker()
    overlay = None
    
    # 2. Fase de Identificação do Nick (Menu)
    print("\n[Aguardando Menu] Capturando Nick automaticamente...")
    while True:
        if launcher and not launcher.is_running:
            return

        img_nick = cap.capture_roi("nick")
        found_nick = vis.detect_nick(img_nick)
        
        if found_nick and len(found_nick) >= 2:
            track.set_nick(found_nick)
            break
        
        time.sleep(2)
    
    # Inicializa o Overlay só depois de detectar o jogo e o nick (ou timeout)
    overlay = start_overlay()
    print("\n[Tracker Ativo] HUD ativado sobre o jogo.")

    try:
        while True:
            if launcher and not launcher.is_running:
                break

            # Verifica se o jogo ainda está aberto
            # (Opcional: se o jogo fechar, o tracker pode parar sozinho)

            img_killfeed = cap.capture_roi("killfeed")
            img_center = cap.capture_roi("icons")
            
            # Detecções
            if vis.check_yellow_kill(img_killfeed):
                track.add_event("kill")
            
            if vis.find_template(img_center, "headshot"):
                track.add_event("headshot")
                # Em Blood Strike, Headshot geralmente vem junto com o ícone de Kill
            
            if vis.find_template(img_center, "kill"):
                track.add_event("kill")

            if vis.find_template(img_center, "death"):
                track.add_event("death")

            # Atualiza o HUD com as estatísticas completas
            if overlay:
                overlay.update_stats(track.get_stats())

            time.sleep(0.05) 
            
    except Exception as e:
        print(f"[Erro] Falha no loop principal: {e}")
    finally:
        print("\n[Encerrando] BS-Counter finalizado.")

if __name__ == "__main__":
    run_tracker_loop()
