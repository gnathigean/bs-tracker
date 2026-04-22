import cv2
import numpy as np
import pytesseract
import os
from config import (
    YELLOW_HSV_LOWER, YELLOW_HSV_UPPER, 
    CONFIDENCE_THRESHOLD, TEMPLATES
)

class Vision:
    def __init__(self):
        # Carrega os templates se existirem
        self.templates = {}
        for name, path in TEMPLATES.items():
            if os.path.exists(path):
                self.templates[name] = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            else:
                print(f"[Vision] Alerta: Template '{name}' não encontrado em {path}")

    def detect_nick(self, img_roi):
        """Usa OCR para detectar o nick do jogador no menu."""
        try:
            # Pré-processamento para OCR
            gray = cv2.cvtColor(img_roi, cv2.COLOR_BGR2GRAY)
            # Aumentar contraste/binarização pode ajudar
            _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
            
            nick = pytesseract.image_to_string(thresh, config='--psm 7').strip()
            return nick
        except Exception as e:
            print(f"[Vision] Erro no OCR: {e}")
            return None

    def check_yellow_kill(self, img_roi):
        """Verifica se há texto amarelo (seu nick) na região do Killfeed."""
        hsv = cv2.cvtColor(img_roi, cv2.COLOR_BGR2HSV)
        
        lower = np.array(YELLOW_HSV_LOWER)
        upper = np.array(YELLOW_HSV_UPPER)
        
        mask = cv2.inRange(hsv, lower, upper)
        
        # Conta quantos pixels amarelos foram encontrados
        yellow_pixels = cv2.countNonZero(mask)
        
        # Se houver uma quantidade mínima de pixels, consideramos que o nick apareceu
        # Este valor (100) pode precisar de ajuste dependendo da resolução
        return yellow_pixels > 100

    def find_template(self, img_roi, template_name):
        """Procura um ícone (headshot, kill, etc) via Template Matching."""
        if template_name not in self.templates:
            return False
            
        img_gray = cv2.cvtColor(img_roi, cv2.COLOR_BGR2GRAY)
        template = self.templates[template_name]
        
        res = cv2.matchTemplate(img_gray, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
        
        if max_val >= CONFIDENCE_THRESHOLD:
            return True
        return False

# Teste simples
if __name__ == "__main__":
    v = Vision()
    print("Módulo Vision carregado.")
