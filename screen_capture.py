import mss
import numpy as np
import cv2
from config import ROI_KILLFEED, ROI_CENTER_ICONS, ROI_MENU_NICK

class ScreenCapture:
    def __init__(self):
        self.sct = mss.mss()
        # Pega a resolução do monitor principal
        self.monitor = self.sct.monitors[1]
        self.width = self.monitor["width"]
        self.height = self.monitor["height"]
        
        print(f"[ScreenCapture] Resolucão detectada: {self.width}x{self.height}")
        
        # Converte porcentagens em pixels reais
        self.rois = {
            "killfeed": self._pct_to_pixel(ROI_KILLFEED),
            "icons": self._pct_to_pixel(ROI_CENTER_ICONS),
            "nick": self._pct_to_pixel(ROI_MENU_NICK)
        }

    def _pct_to_pixel(self, roi_pct):
        """Converte ROI de porcentagem para coordenadas de pixel para o MSS."""
        return {
            "top": int(self.height * roi_pct["top"]),
            "left": int(self.width * roi_pct["left"]),
            "width": int(self.width * roi_pct["width"]),
            "height": int(self.height * roi_pct["height"])
        }

    def capture_roi(self, region_name):
        """Captura uma região específica e retorna como imagem OpenCV (numpy array)."""
        if region_name not in self.rois:
            return None
            
        roi = self.rois[region_name]
        # O MSS usa o formato de dicionário com top, left, width, height
        screenshot = self.sct.grab(roi)
        
        # Converte para formato OpenCV (BGR)
        img = np.array(screenshot)
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        
        return img

    def get_full_screen(self):
        """Captura a tela inteira (usar com moderação para performance)."""
        screenshot = self.sct.grab(self.monitor)
        img = np.array(screenshot)
        return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

# Teste rápido se rodado diretamente
if __name__ == "__main__":
    cap = ScreenCapture()
    img_kill = cap.capture_roi("killfeed")
    if img_kill is not None:
        print("Captura da ROI do Killfeed realizada com sucesso.")
        # cv2.imwrite("test_killfeed.png", img_kill) # Para debug
