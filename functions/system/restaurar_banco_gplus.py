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


def restaurar_banco_gplus(e=None):
    """Executa o procedimento de restauração do banco conforme o script .bat original"""
    import os
    import tempfile
    from tkinter import simpledialog, messagebox
    
    # Configuração da senha
    SENHA_CORRETA = "47587"
    TENTATIVAS_MAXIMAS = 3
    
    # Verificação de senha
    tentativas = TENTATIVAS_MAXIMAS
    while tentativas > 0:
        senha = simpledialog.askstring(
            "Autenticação Necessária",
            f"Digite a senha de administração (tentativas restantes: {tentativas}):",
            show='*'
        )
        
        if senha is None:  # Usuário cancelou
            return
        
        if senha == SENHA_CORRETA:
            break
            
        tentativas -= 1
        messagebox.showwarning("Senha Incorreta", f"Senha incorreta. Tentativas restantes: {tentativas}")
    else:
        messagebox.showerror("Acesso Bloqueado", "Número máximo de tentativas excedido.")
        return
    
    # Conteúdo do script que será executado no console
    script_content = r'''
import os
import subprocess
import time
from colorama import init, Fore

init(autoreset=True)

def print_header(title):
    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + f"{title:^60}")
    print(Fore.CYAN + "=" * 60)

def stop_services():
    """Para os serviços necessários antes de manipular os arquivos"""
    services = ["FirebirdServerDefaultInstance", "GplusAPI", "GplusEstoque"]
    for service in services:
        try:
            print(Fore.YELLOW + f"Parando serviço {service}...")
            subprocess.run(f'net stop "{service}"', shell=True, check=True, timeout=30)
            print(Fore.GREEN + f"Serviço {service} parado com sucesso!")
        except subprocess.CalledProcessError:
            print(Fore.YELLOW + f"AVISO: Não foi possível parar o serviço {service}")
        except subprocess.TimeoutExpired:
            print(Fore.YELLOW + f"AVISO: Timeout ao parar o serviço {service}")

def start_services():
    """Reinicia os serviços após a operação"""
    services = ["FirebirdServerDefaultInstance", "GplusAPI", "GplusEstoque"]
    for service in services:
        try:
            print(Fore.YELLOW + f"Iniciando serviço {service}...")
            subprocess.run(f'net start "{service}"', shell=True, check=True, timeout=30)
            print(Fore.GREEN + f"Serviço {service} iniciado com sucesso!")
        except subprocess.CalledProcessError:
            print(Fore.YELLOW + f"AVISO: Não foi possível iniciar o serviço {service}")
        except subprocess.TimeoutExpired:
            print(Fore.YELLOW + f"AVISO: Timeout ao iniciar o serviço {service}")

print_header("BACKUP E RESTAURAÇÃO DO BANCO GPLUS")

# Verificar admin
try:
    is_admin = os.getuid() == 0
except AttributeError:
    import ctypes
    is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0

if not is_admin:
    input(Fore.RED + "ERRO: Execute como administrador. Pressione ENTER para sair...")
    exit()

# Configurações (exatamente como no .bat)
USER = "SYSDBA"
PASS = "masterkey"
OLD_DB = r"C:\Gplus\DADOS\gplus.fdb"
BACKUP = r"C:\Gplus\BACKUP\gplus.fbk"
NEW_DB = r"C:\Gplus\DADOS\gplus_novo.fdb"
OLD_RENAME = r"C:\Gplus\DADOS\gplus_antigo.fdb"
TEMP_RENAME = r"C:\Gplus\DADOS\TEMP_RENAME.FDB"
FINAL_DB = r"C:\Gplus\DADOS\GPLUS.FDB"

# Criar pasta de backup se não existir (como no .bat)
if not os.path.exists(r"C:\Gplus\BACKUP"):
    print(Fore.YELLOW + "Criando a pasta de backup...")
    os.makedirs(r"C:\Gplus\BACKUP")

# Detectar versão do Firebird (adaptado do .bat)
GBAK_PATH = ""
possible_paths = [
    r"C:\Program Files\Firebird\Firebird_2_5\bin\gbak.exe",
    r"C:\Program Files\Firebird\Firebird_5_0\gbak.exe",
    r"C:\Program Files (x86)\Firebird\Firebird_2_5\bin\gbak.exe"
]

for path in possible_paths:
    if os.path.exists(path):
        GBAK_PATH = path
        break

if not GBAK_PATH:
    input(Fore.RED + "ERRO: gbak.exe não encontrado. Verifique a instalação do Firebird.\nPressione ENTER para sair...")
    exit()

print(Fore.GREEN + f"gbak.exe encontrado em: {GBAK_PATH}")

try:
    # 1. Parar serviços antes de manipular arquivos
    print_header("0/4: PARANDO SERVIÇOS")
    stop_services()
    time.sleep(5)  # Esperar para garantir que os serviços pararam

    # 2. Fazer backup do banco antigo (exatamente como no .bat)
    print_header("1/4: FAZENDO BACKUP DO BANCO ANTIGO")
    if not os.path.exists(OLD_DB):
        input(Fore.RED + f"ERRO: Banco original não encontrado em {OLD_DB}\nPressione ENTER para sair...")
        start_services()  # Reinicia serviços antes de sair
        exit()
    
    print(Fore.CYAN + f"Origem: {OLD_DB}")
    print(Fore.CYAN + f"Destino: {BACKUP}")
    
    result = subprocess.run(
        f'"{GBAK_PATH}" -b -v -user {USER} -password {PASS} "{OLD_DB}" "{BACKUP}"',
        shell=True,
        check=True
    )
    print(Fore.GREEN + "Backup realizado com sucesso!")

    # 3. Restaurar novo banco (exatamente como no .bat)
    print_header("2/4: RESTAURANDO NOVO BANCO")
    print(Fore.CYAN + f"Origem: {BACKUP}")
    print(Fore.CYAN + f"Destino: {NEW_DB}")
    
    if os.path.exists(NEW_DB):
        print(Fore.YELLOW + "Removendo banco novo existente...")
        os.remove(NEW_DB)
    
    result = subprocess.run(
        f'"{GBAK_PATH}" -c -v -user {USER} -password {PASS} "{BACKUP}" "{NEW_DB}"',
        shell=True,
        check=True,
        timeout=600
    )
    print(Fore.GREEN + "Restauração concluída com sucesso!")

    # 4. Renomear banco antigo (exatamente como no .bat)
    print_header("3/4: RENOMEANDO BANCO ANTIGO")
    print(Fore.CYAN + f"Renomeando {OLD_DB} para {OLD_RENAME}")
    
    if os.path.exists(OLD_RENAME):
        print(Fore.YELLOW + "Removendo versão anterior do banco antigo...")
        os.remove(OLD_RENAME)
    
    try:
        os.rename(OLD_DB, OLD_RENAME)
        print(Fore.GREEN + "Banco antigo renomeado com sucesso!")
    except PermissionError as e:
        print(Fore.RED + f"ERRO: Não foi possível renomear o banco antigo. Verifique se todos os processos foram encerrados.")
        print(Fore.RED + f"Detalhes: {str(e)}")
        start_services()
        exit()

    # 5. Mover novo banco (exatamente como no .bat)
    print_header("4/4: ATIVANDO NOVO BANCO")
    print(Fore.CYAN + f"Movendo {NEW_DB} para {TEMP_RENAME}")
    
    if os.path.exists(TEMP_RENAME):
        print(Fore.YELLOW + "Removendo arquivo temporário existente...")
        os.remove(TEMP_RENAME)
    
    os.rename(NEW_DB, TEMP_RENAME)
    print(Fore.CYAN + f"Renomeando para GPLUS.FDB")
    
    if os.path.exists(FINAL_DB):
        print(Fore.YELLOW + "Removendo versão anterior do GPLUS.FDB...")
        os.remove(FINAL_DB)
    
    os.rename(TEMP_RENAME, FINAL_DB)
    print(Fore.GREEN + "Novo banco ativado com sucesso!")

    # Reiniciar serviços
    print_header("REINICIANDO SERVIÇOS")
    start_services()

    print_header("PROCESSO CONCLUÍDO")
    print(Fore.GREEN + f"Banco antigo renomeado para: {OLD_RENAME}")
    print(Fore.GREEN + f"Banco novo ativado em: {FINAL_DB}")

except subprocess.CalledProcessError as e:
    print(Fore.RED + f"ERRO: Falha ao executar comando (código {e.returncode})")
    print(Fore.RED + str(e))
    start_services()  # Tenta reiniciar serviços mesmo em caso de erro
except Exception as e:
    print(Fore.RED + "ERRO CRÍTICO:")
    print(Fore.RED + str(e))
    start_services()  # Tenta reiniciar serviços mesmo em caso de erro
finally:
    # Limpeza de arquivos temporários
    temp_files = [NEW_DB, TEMP_RENAME]
    for file in temp_files:
        if os.path.exists(file):
            try:
                os.remove(file)
                print(Fore.YELLOW + f"Arquivo temporário removido: {file}")
            except:
                print(Fore.RED + f"AVISO: Não foi possível remover arquivo temporário: {file}")

input("\nPressione ENTER para sair...")
'''

    # Criar arquivo temporário
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
        f.write(script_content)
        script_path = f.name

    # Executar em novo console
    os.system(f'start cmd /k python "{script_path}"')

def main():
    """Permite rodar diretamente pelo .exe"""
    restaurar_banco_gplus()


if __name__ == "__main__":
    main()    