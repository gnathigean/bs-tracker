import sys

def test_imports():
    print("Verificando ambiente Python...")
    try:
        import cv2
        print(f"[OK] OpenCV instalado (versão {cv2.__version__})")
    except ImportError:
        print("[ERRO] OpenCV não encontrado. Rode: pip install opencv-python")

    try:
        import mss
        print(f"[OK] MSS instalado")
    except ImportError:
        print("[ERRO] MSS não encontrado. Rode: pip install mss")

    try:
        import numpy as np
        print(f"[OK] Numpy instalado")
    except ImportError:
        print("[ERRO] Numpy não encontrado. Rode: pip install numpy")

    try:
        import pytesseract
        # Verifica se o executável do tesseract está no PATH (comum em Linux)
        print(f"[OK] Pytesseract (wrapper) instalado")
    except ImportError:
        print("[ERRO] Pytesseract não encontrado. Rode: pip install pytesseract")

    print("\n[INFO] Se você está no Linux, certifique-se de ter instalado o tesseract-ocr via sudo apt install tesseract-ocr")

if __name__ == "__main__":
    test_imports()
