import os
import ctypes
import socket
import win32print
import win32api
from colorama import init, Fore, Style
from tkinter import messagebox, simpledialog
from tkinter import messagebox
from datetime import datetime
from bs4 import BeautifulSoup


def encerrar_processos_gplus(e=None):
    import os
    import subprocess
    import tempfile

    script_path = os.path.join(tempfile.gettempdir(), "encerrar_processos_gplus_temp.py")

    with open(script_path, "w", encoding="utf-8") as f:
        f.write(r'''
import os
import subprocess
from colorama import init, Fore

init(autoreset=True)

print(Fore.RED + '-' * 50)
print(Fore.RED + '      ENCERRANDO PROCESSOS DO GPLUS')
print(Fore.RED + '-' * 50)

pasta_gplus = r"C:\Gplus"

if not os.path.exists(pasta_gplus):
    print(Fore.RED + "Erro: A pasta C:\\Gplus não foi encontrada.")
    input("Pressione ENTER para sair...")
    exit()

exes = [f for f in os.listdir(pasta_gplus) if f.endswith(".exe")]
processos_finalizados = []

if not exes:
    print(Fore.YELLOW + "Nenhum arquivo .exe encontrado na pasta C:\\Gplus.")
else:
    for exe in exes:
        nome_processo = exe
        result = subprocess.call(f'taskkill /f /im "{nome_processo}" >nul 2>&1', shell=True)
        if result == 0:
            print(Fore.GREEN + f"[FINALIZADO] {nome_processo}")
            processos_finalizados.append(nome_processo)
        else:
            print(Fore.YELLOW + f"[IGNORADO] {nome_processo} não estava em execução ou não pôde ser encerrado.")

if processos_finalizados:
    print(Fore.GREEN + f"Total de processos encerrados: {len(processos_finalizados)}")
else:
    print(Fore.YELLOW + "Nenhum processo foi encerrado.")

# Pergunta se deseja parar o serviço Firebird
resposta = input(Fore.CYAN + "\\nDeseja parar o serviço Firebird? (s/n): ").strip().lower()
if resposta == 's':
    result = subprocess.call("net stop FirebirdServerDefaultInstance", shell=True)
    if result == 0:
        print(Fore.GREEN + "Serviço Firebird parado com sucesso.")
    else:
        print(Fore.RED + "Erro ao parar o serviço Firebird. Verifique permissões de administrador.")

input("\\nPressione ENTER para sair...")
''')

    # Abre o console executando o script temporário
    os.system(f'start cmd /k python "{script_path}"')

def main():
    """Permite rodar diretamente pelo .exe"""
    encerrar_processos_gplus()


if __name__ == "__main__":
    main()    