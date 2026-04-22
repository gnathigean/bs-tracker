import cv2

# Configurações do Usuário
MONITOR_RESOLUTION = (1920, 1080)  # (Largura, Altura) - A SER DEFINIDO PELO USUÁRIO
PLAYER_NICKNAME = "SeuNickAqui"     # Nick que aparece no Killfeed - A SER DEFINIDO PELO USUÁRIO

# Configurações de Captura (ROI - Region of Interest)
# Agora usando proporções (0.0 a 1.0) para funcionar em qualquer resolução
# Formato: (top, left, width, height) em porcentagem da tela

ROI_KILLFEED = {
    "top": 0.05,    # 5% do topo
    "left": 0.01,   # 1% da esquerda
    "width": 0.25,  # 25% da largura da tela
    "height": 0.35  # 35% da altura da tela
}

ROI_CENTER_ICONS = {
    "top": 0.35,    # 35% do topo
    "left": 0.40,   # 40% da esquerda
    "width": 0.20,  # 20% da largura da tela
    "height": 0.20  # 20% da altura da tela
}

ROI_MENU_NICK = {
    "top": 0.02,    # 2% do topo
    "left": 0.05,   # 5% da esquerda
    "width": 0.15,  # 15% da largura
    "height": 0.05  # 5% da altura
}



# Caminhos de Assets
ASSETS_PATH = "assets/"
TEMPLATES = {
    "kill": f"{ASSETS_PATH}kill_icon.png",
    "headshot": f"{ASSETS_PATH}headshot_icon.png",
    "death": f"{ASSETS_PATH}death_icon.png"
}

# Configurações de Visão Computacional
CONFIDENCE_THRESHOLD = 0.7
GRAYSCALE_ENABLED = True

# Range de cores HSV para o Nick Amarelo (Ajustar se necessário)
# No OpenCV: H (0-179), S (0-255), V (0-255)
YELLOW_HSV_LOWER = [20, 100, 100]
YELLOW_HSV_UPPER = [35, 255, 255]

# Tracker
DETECTION_COOLDOWN = 2.0  # segundos

