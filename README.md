# 🎯 Blood Strike Stats Tracker (BS-Counter)

O **BS-Counter** é um rastreador de estatísticas em tempo real para o jogo **Blood Strike**. Ele utiliza Visão Computacional (OpenCV) e OCR para monitorar sua performance de forma 100% externa, garantindo segurança total contra sistemas anti-cheat.

![Versão 3.0](https://img.shields.io/badge/Versão-3.0-blueviolet)
![Plataforma](https://img.shields.io/badge/Plataforma-Windows-blue)
![Linguagem](https://img.shields.io/badge/Linguagem-Python-yellow)

## ✨ Funcionalidades

- 🚀 **Automação Total**: O programa aguarda a inicialização do jogo e detecta seu Nick no menu automaticamente.
- 📊 **Métricas Avançadas**: Acompanhe Kills, Mortes, Headshots, K/D Ratio e a Taxa de HS (HS Rate %).
- 🖥️ **Overlay HUD**: HUD transparente e "sempre no topo" que funciona sobre o jogo.
- 🖱️ **Click-Through**: O HUD é indetectável ao clique, permitindo que você controle seu personagem sem interrupções.
- 📦 **Compilado**: Script pronto para gerar um executável (.exe) de arquivo único.

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **OpenCV**: Processamento de imagem e detecção de ícones.
- **MSS**: Captura de tela de alta velocidade (High FPS).
- **Pytesseract/EasyOCR**: Reconhecimento de texto para identificar o Nick.
- **Tkinter**: Interface gráfica e Overlay HUD.
- **PyInstaller**: Para geração do executável final.

## 🚀 Como Usar

### 1. Pré-requisitos
Certifique-se de ter o Python instalado e o Tesseract OCR (necessário para o reconhecimento de nick).

### 2. Instalação
```bash
git clone https://github.com/gnathigean/bs-tracker.git
cd bs-tracker
pip install -r requirements.txt
```

### 3. Configuração de Assets
Coloque os prints dos ícones de kill e headshot na pasta `assets/`:
- `kill_icon.png`
- `headshot_icon.png`
- `death_icon.png`

### 4. Execução
Execute o lançador:
```bash
python launcher.py
```

## 🏗️ Gerando o Executável (.exe)
Para gerar o executável no Windows:
```bash
python build_exe.py
```
O arquivo final estará na pasta `dist/`.

## ⚠️ Aviso Legal
Este projeto foi desenvolvido apenas para fins educacionais e de monitoramento de performance pessoal. O software não altera arquivos do jogo, não lê memória RAM e não injeta código, respeitando os termos de uso de aplicativos externos.

---
Desenvolvido por [Gnathigean](https://github.com/gnathigean)
