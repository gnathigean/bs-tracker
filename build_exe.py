import PyInstaller.__main__
import os

def build():
    print("Iniciando processo de build do BS-Counter...")
    
    # Define o nome do arquivo principal e o nome do executável final
    main_script = "launcher.py"
    exe_name = "BS-Counter"
    
    # Configurações do PyInstaller
    params = [
        main_script,
        f"--name={exe_name}",
        "--onefile",        # Gera apenas um arquivo .exe
        "--windowed",       # Não abre o console ao iniciar (GUI)
        "--noconfirm",      # Sobrescreve sem perguntar
        "--clean",          # Limpa cache do PyInstaller
        # Se você tiver um arquivo de ícone (ico), descomente a linha abaixo:
        # "--icon=assets/icon.ico",
        
        # Adiciona a pasta assets ao executável
        "--add-data=assets:assets",
    ]
    
    # Se houver mais arquivos que precisam ser incluídos explicitamente, adicione aqui
    # Ex: "--add-data=config.py:."
    
    PyInstaller.__main__.run(params)
    
    print("\n" + "="*40)
    print(f"Build concluído! O executável está na pasta 'dist/'.")
    print("Lembre-se de colocar as imagens do seu nick e ícones de kill na pasta 'assets' local se elas não forem fixas.")
    print("="*40)

if __name__ == "__main__":
    if os.name == 'nt':
        build()
    else:
        print("Este script deve ser executado em ambiente Windows para gerar o .exe corretamente.")
