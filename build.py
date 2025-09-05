# build.py
import os
import subprocess
import sys

def build_app():
    # Verificar se o PyInstaller está instalado
    try:
        import PyInstaller
    except ImportError:
        print("Instalando PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
    
    # Verificar se existe um arquivo de ícone
    icone_path = None
    for possible_icon in ["seu_icone.ico", "icone.ico", "icon.ico", "ico.ico"]:
        if os.path.exists(possible_icon):
            icone_path = possible_icon
            break
    
    # Construir comando PyInstaller
    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=SuporteGplus",
        "--add-data=functions;functions",
        "--add-data=utils;utils",
    ]
    
    # Adicionar ícone se encontrado
    if icone_path:
        cmd.append(f"--icon={icone_path}")
        print(f"Usando ícone: {icone_path}")
    else:
        print("AVISO: Nenhum arquivo de ícone encontrado. Usando ícone padrão.")
    
    # Adicionar arquivo principal e executar
    cmd.append("main.py")
    
    print("Construindo executável...")
    print("Comando:", " ".join(cmd))
    subprocess.check_call(cmd)
    print("Build completo! Verifique a pasta 'dist'.")

if __name__ == "__main__":
    build_app()