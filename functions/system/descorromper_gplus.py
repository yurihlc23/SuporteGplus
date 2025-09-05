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


def descorromper_gplus(e=None):
    """Executa o procedimento de descorrompimento do banco em um console separado com autenticação"""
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
    
    # Confirmação final antes de executar
    confirmacao = messagebox.askyesno(
        "CONFIRMAÇÃO FINAL",
        "ATENÇÃO: PROCEDIMENTO CRÍTICO\n\n"
        "Este processo irá tentar RECUPERAR o banco de dados.\n\n"
        "Certifique-se que:\n"
        "1. Todos os programas do Gplus estão FECHADOS\n"
        "2. Todos os computadores da loja estão DESCONECTADOS\n"
        "3. Há backup recente do banco de dados\n\n"
        "Deseja realmente continuar?",
        icon='warning'
    )
    
    if not confirmacao:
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

def safe_rename(src, dst):
    """Renomeia arquivo com verificação de existência"""
    if os.path.exists(dst):
        print(Fore.YELLOW + f"AVISO: Arquivo {dst} já existe, removendo...")
        try:
            os.remove(dst)
        except Exception as e:
            print(Fore.RED + f"ERRO: Não foi possível remover {dst}: {str(e)}")
            return False
    try:
        os.rename(src, dst)
        return True
    except Exception as e:
        print(Fore.RED + f"ERRO: Falha ao renomear {src} para {dst}: {str(e)}")
        return False

print_header("PROCEDIMENTO DE DESCORROMPIMENTO DO BANCO GPLUS")

# Verificar privilégios de administrador
try:
    is_admin = os.getuid() == 0
except AttributeError:
    import ctypes
    is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0

if not is_admin:
    input(Fore.RED + "\nERRO: Execute como administrador. Pressione ENTER para sair...")
    exit()

# Configurações de caminhos
FB_PATHS = [
    r"C:\Program Files\Firebird\Firebird_5_0",
    r"C:\Program Files\Firebird\Firebird_2_5",
    r"C:\Program Files (x86)\Firebird\Firebird_2_5"
]

GP_DB = r"C:\Gplus\DADOS\GPLUS.fdb"
GP_DB_DIR = r"C:\Gplus\DADOS"

# Detectar versão do Firebird
fb_path = ""
fb_db_path = ""

for path in FB_PATHS:
    if os.path.exists(path):
        fb_path = path
        if "Firebird_5_0" in path:
            fb_db_path = path
        else:
            fb_db_path = os.path.join(path, "bin")
        print(Fore.GREEN + f"\nFirebird detectado em: {fb_path}")
        break
else:
    input(Fore.RED + "\nERRO: Nenhuma versão do Firebird foi encontrada. Pressione ENTER para sair...")
    exit()

# Verificar se o banco de dados existe
if not os.path.exists(GP_DB):
    input(Fore.RED + f"\nERRO: Banco de dados não encontrado em: {GP_DB}\nPressione ENTER para sair...")
    exit()

# Definir caminhos temporários
TEMP_DB = os.path.join(fb_db_path, "GPLUS.fdb")
NEW_DB = os.path.join(fb_db_path, "Gplusok.fdb")
FINAL_DB = os.path.join(GP_DB_DIR, "GPLUS.fdb")
BACKUP_DB = os.path.join(GP_DB_DIR, "GPLUSOLD.fdb")

try:
    # ETAPA 1: Copiar banco para pasta do Firebird
    print_header("ETAPA 1/8: COPIAR BANCO PARA PASTA DO FIREBIRD")
    if os.path.exists(TEMP_DB):
        print(Fore.YELLOW + "Removendo cópia temporária existente...")
        os.remove(TEMP_DB)
    
    print(Fore.CYAN + f"\nCopiando {GP_DB} para {TEMP_DB}...")
    subprocess.run(f'copy "{GP_DB}" "{TEMP_DB}" /Y', shell=True, check=True)
    print(Fore.GREEN + "Cópia realizada com sucesso!")

    # ETAPA 2: Preparar ambiente de recuperação
    print_header("ETAPA 2/8: PREPARAR AMBIENTE DE RECUPERAÇÃO")
    os.chdir(fb_db_path)
    
    if not os.path.exists("GPLUS.fdb"):
        input(Fore.RED + "\nERRO: Cópia do banco não encontrada na pasta do Firebird\nPressione ENTER para sair...")
        exit()

    print(Fore.CYAN + "\nRenomeando arquivo para recuperação...")
    if not safe_rename("GPLUS.fdb", "dados.FDB"):
        input(Fore.RED + "\nERRO: Não foi possível renomear o arquivo\nPressione ENTER para sair...")
        exit()

    # ETAPA 3: Executar procedimento de recuperação
    print_header("ETAPA 3/8: EXECUTAR PROCEDIMENTO DE RECUPERAÇÃO")
    COMMANDS = [
        ('GFIX', '-v -full -user SYSDBA -password masterkey "dados.FDB"'),
        ('GFIX', '-rollback all -user SYSDBA -password masterkey "dados.FDB"'),
        ('GFIX', '-mend -full -ignore -user SYSDBA -password masterkey "dados.FDB"')
    ]

    for cmd, args in COMMANDS:
        print(Fore.CYAN + f"\nExecutando: {cmd} {args}")
        try:
            subprocess.run(f'{cmd} {args}', shell=True, check=True, timeout=300)
            print(Fore.GREEN + "Comando executado com sucesso!")
        except subprocess.TimeoutExpired:
            print(Fore.YELLOW + "AVISO: Comando demorou muito, continuando...")
        except subprocess.CalledProcessError as e:
            print(Fore.RED + f"\nERRO ao executar comando (código {e.returncode}):")
            print(Fore.RED + str(e))
            continue

    # ETAPA 4: Criar backup do banco recuperado
    print_header("ETAPA 4/8: CRIAR BACKUP DO BANCO RECUPERADO")
    if os.path.exists("dados.FBK"):
        print(Fore.YELLOW + "Removendo arquivo de backup existente...")
        os.remove("dados.FBK")
    
    print(Fore.CYAN + "\nCriando backup do banco recuperado...")
    subprocess.run('GBAK -backup -v -ignore -user SYSDBA -password masterkey "dados.FDB" "dados.FBK"', 
                  shell=True, check=True, timeout=600)
    
    # ETAPA 5: Renomear arquivos temporários
    print_header("ETAPA 5/8: RENOMEAR ARQUIVOS TEMPORÁRIOS")
    if not safe_rename("dados.FDB", "dados.OLD"):
        input(Fore.RED + "\nERRO: Não foi possível renomear arquivo temporário\nPressione ENTER para sair...")
        exit()

    # ETAPA 6: Restaurar banco do backup
    print_header("ETAPA 6/8: RESTAURAR BANCO DO BACKUP")
    print(Fore.CYAN + "\nRestaurando banco a partir do backup...")
    subprocess.run('GBAK -create -v -user SYSDBA -password masterkey "dados.FBK" "dados.FDB"', 
                  shell=True, check=True, timeout=600)
    
    if not safe_rename("dados.FDB", "Gplusok.fdb"):
        input(Fore.RED + "\nERRO: Não foi possível criar banco recuperado\nPressione ENTER para sair...")
        exit()

    # ETAPA 7: Preparar substituição do banco original
    print_header("ETAPA 7/8: PREPARAR SUBSTITUIÇÃO DO BANCO ORIGINAL")
    print(Fore.CYAN + "\nCopiando banco recuperado para pasta original...")
    
    # Garantir que o arquivo final não existe
    final_temp_path = os.path.join(GP_DB_DIR, "GPLUS_TEMP.fdb")
    if os.path.exists(final_temp_path):
        os.remove(final_temp_path)
    
    subprocess.run(f'copy "{NEW_DB}" "{final_temp_path}" /Y', shell=True, check=True)

    # ETAPA 8: Substituir banco original
    print_header("ETAPA 8/8: SUBSTITUIR BANCO ORIGINAL")
    print(Fore.CYAN + "\nParando serviços...")
    subprocess.run('sc stop "FirebirdServerDefaultInstance"', shell=True)
    time.sleep(5)

    print(Fore.CYAN + "\nCriando backup do banco original...")
    if os.path.exists(GP_DB):
        if os.path.exists(BACKUP_DB):
            os.remove(BACKUP_DB)
        os.rename(GP_DB, BACKUP_DB)
        print(Fore.GREEN + f"Backup criado: {BACKUP_DB}")
    
    print(Fore.CYAN + "\nAtivando banco recuperado...")
    os.rename(final_temp_path, FINAL_DB)

    print(Fore.CYAN + "\nReiniciando serviços...")
    SERVICES = ["FirebirdServerDefaultInstance", "GplusAPI", "GplusEstoque", "GplusPromocao"]
    for service in SERVICES:
        try:
            subprocess.run(f'sc start "{service}"', shell=True, timeout=30)
            print(Fore.GREEN + f"Serviço {service} iniciado com sucesso!")
        except Exception as e:
            print(Fore.YELLOW + f"AVISO: Não foi possível iniciar o serviço {service}: {str(e)}")

    print_header("PROCEDIMENTO CONCLUÍDO COM SUCESSO!")
    print(Fore.GREEN + "\nBanco de dados descorrompido e substituído com sucesso!")
    print(Fore.GREEN + f"\nBackup do banco original: {BACKUP_DB}")
    print(Fore.GREEN + f"Novo banco ativado em: {FINAL_DB}")

except subprocess.CalledProcessError as e:
    print(Fore.RED + f"\nERRO: Falha ao executar comando (código {e.returncode})")
    print(Fore.RED + str(e))
except Exception as e:
    print(Fore.RED + "\nERRO CRÍTICO:")
    print(Fore.RED + str(e))
finally:
    # Limpeza de arquivos temporários
    print(Fore.CYAN + "\nLimpando arquivos temporários...")
    TEMP_FILES = ["dados.OLD", "dados.FBK", "Gplusok.fdb", "GPLUS_TEMP.fdb"]
    for file in TEMP_FILES:
        full_path = os.path.join(fb_db_path, file) if not file.startswith("GPLUS") else os.path.join(GP_DB_DIR, file)
        if os.path.exists(full_path):
            try:
                os.remove(full_path)
                print(Fore.YELLOW + f"Removido: {full_path}")
            except Exception as e:
                print(Fore.RED + f"Erro ao remover {full_path}: {str(e)}")

input("\nPressione ENTER para finalizar...")
'''

    # Criar arquivo temporário
    import tempfile
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
        f.write(script_content)
        script_path = f.name

    # Executar em novo console
    os.system(f'start cmd /k python "{script_path}"')

def main():
    """Permite rodar diretamente pelo .exe"""
    descorromper_gplus()


if __name__ == "__main__":
    main()