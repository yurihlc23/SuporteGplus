import os
import ctypes
import socket
import win32print
import win32api
import tempfile
from colorama import init, Fore, Style
from tkinter import messagebox, simpledialog
from tkinter import messagebox
from datetime import datetime
from bs4 import BeautifulSoup

def verificar_gplus(e=None):
    import os
    import tempfile

    # Cria no diretório temporário do Windows
    script_path = os.path.join(tempfile.gettempdir(), "verificar_gplus_temp.py")

    with open(script_path, "w", encoding="utf-8") as f:
        f.write("""
import os
import subprocess
import shutil
from colorama import init, Fore

init(autoreset=True)

print(Fore.GREEN + '-' * 42)
print(Fore.GREEN + '         VERIFICAÇÃO DO GPLUS')
print(Fore.GREEN + '    serviços, arquivos e processos')
print(Fore.GREEN + '-' * 42)

caminhoExe = r'C:\\Gplus'
origem_fbclient = os.path.join(caminhoExe, 'fbclient.dll')

servicos = [
    "GplusApi", "GplusPromocao", "GplusBackup", "GplusEstoque", "FirebirdServerDefaultInstance"
]

executaveis = [
    "uploadCashierOpening.exe", "uploadCashierClosing.exe", "uploadSale.exe", "GplusTaskManager.exe",
    "ApiKDS.exe", "ibexpert.exe", "GplusApi.exe", "oPlus.exe", "GplusPromocao.exe",
    "BackupGplusAutomatico.exe", "MonitorGplus.exe", "GpIfood.exe", "GplusDocFisco.exe",
    "IntegradorDocFisco.exe", "Retaguarda.exe", "Gplus.exe", "FrenteCaixa.exe", "Boleto.exe",
    "AgendaGplus.exe", "GplusServidor.exe", "Configurador.exe", "ConfiguradorGpOmie.exe",
    "AgruparPedidosOmie.exe", "GeradorEtiqueta.exe", "EmissorFiscal.exe", "GpOmie.exe",
    "Impressor.exe", "MicroTerminal.exe", "NFe.exe", "OS.exe", "Recebimento.exe",
    "ServidorMobile.exe", "ApiInfinite.exe", "Terminal.exe", "GpToGo.exe", "GplusImagens.exe",
    "Integrador.exe", "eventConduit.exe", "ValidateFirebird1.0.exe", "AtualizarDocFisco2.0.exe",
    "BaixarEstoque2.0.exe", "DocFisco2.0.exe", "GeradorJson.exe", "LicenseManager1.0.exe",
    "LimpezaDados1.0.exe", "StatusXML2.0.exe", "UploadFechamentos2.0.exe", "UploadVendas2.0.exe"
]

executaveis_criticos = [
    "GplusTaskManager.exe", "ApiKDS.exe", "ApiInfinite.exe", "EmissorFiscal.exe",
    "GplusServidor.exe", "GpToGo.exe", "GpIfood.exe", "Impressor.exe", "Integrador.exe"
]

pastas_fbclient = [r"C:\\Windows\\System32", r"C:\\Windows\\SysWOW64"]
faltando_servicos = []
faltando_arquivos = []
processos_nao_rodando = []
faltando_fbclient = []
processos_criticos_parados = []

print('\\n' + Fore.CYAN + 'Verificando SERVIÇOS...')
for srv in servicos:
    result = subprocess.run(["sc", "query", srv], capture_output=True, text=True)
    if "FAILED" in result.stdout or "1060" in result.stdout:
        print(Fore.RED + f"[FALTANDO] Serviço: {srv}")
        faltando_servicos.append(srv)
    else:
        print(Fore.GREEN + f"[OK] Serviço: {srv} encontrado")

print('\\n' + Fore.CYAN + f"Verificando ARQUIVOS .exe em {caminhoExe}...")
for exe in executaveis:
    if os.path.exists(os.path.join(caminhoExe, exe)):
        print(Fore.GREEN + f"[OK] Arquivo: {exe} encontrado")
    else:
        print(Fore.RED + f"[FALTANDO] Arquivo: {exe}")
        faltando_arquivos.append(exe)

print('\\n' + Fore.CYAN + "Verificando PROCESSOS EM EXECUÇÃO...")
for exe in executaveis:
    result = subprocess.run(["tasklist", "/FI", f"IMAGENAME eq {exe}"], capture_output=True, text=True)
    if exe.lower() in result.stdout.lower():
        print(Fore.GREEN + f"[OK] Processo rodando: {exe}")
    else:
        print(Fore.YELLOW + f"[NÃO RODANDO] Processo: {exe}")
        processos_nao_rodando.append(exe)

print('\\n' + Fore.CYAN + "Verificando EXISTÊNCIA DO fbclient.dll...")
for pasta in pastas_fbclient:
    dll_path = os.path.join(pasta, "fbclient.dll")
    if os.path.exists(dll_path):
        print(Fore.GREEN + f"[OK] fbclient.dll encontrado em {pasta}")
    else:
        print(Fore.RED + f"[FALTANDO] fbclient.dll em {pasta}")
        faltando_fbclient.append(pasta)
        # Tenta copiar o arquivo
        if os.path.exists(origem_fbclient):
            try:
                shutil.copy2(origem_fbclient, dll_path)
                print(Fore.YELLOW + f"[COPIADO] fbclient.dll copiado para {pasta}")
            except Exception as e:
                print(Fore.RED + f"[ERRO] Falha ao copiar para {pasta}: {str(e)}")
        else:
            print(Fore.RED + "[ERRO] fbclient.dll de origem não encontrado em C:\\Gplus")

print('\\n' + Fore.CYAN + '-' * 42)
print(Fore.CYAN + '     VERIFICAÇÃO DE PROCESSOS CRÍTICOS')
print(Fore.CYAN + '-' * 42)

# Verificar se Firebird está em execução
firebird_em_execucao = True
result_fb = subprocess.run(["sc", "query", "FirebirdServerDefaultInstance"], capture_output=True, text=True)
if "RUNNING" in result_fb.stdout:
    print(Fore.GREEN + "[OK] Serviço FirebirdServerDefaultInstance está em execução.")
else:
    print(Fore.RED + "[ALERTA] Serviço FirebirdServerDefaultInstance NÃO está rodando.")
    firebird_em_execucao = False
    processos_criticos_parados.append("SERVIÇO: FirebirdServerDefaultInstance")

# Verificar processos críticos .exe
for exe in executaveis_criticos:
    result = subprocess.run(["tasklist", "/FI", f"IMAGENAME eq {exe}"], capture_output=True, text=True)
    if exe.lower() in result.stdout.lower():
        print(Fore.GREEN + f"[OK] {exe} em execução.")
    else:
        print(Fore.RED + f"[ALERTA] {exe} NÃO está rodando.")
        processos_criticos_parados.append(exe)


# Perguntar se deseja iniciar processos críticos parados
if processos_criticos_parados:
    resposta = input(Fore.MAGENTA + "\\nDeseja inicializar os processos críticos que não estão rodando (incluindo Firebird)? (s/n): ").strip().lower()
    if resposta == 's':
        for proc in processos_criticos_parados:
            if proc.startswith("SERVIÇO:"):
                servico = proc.split("SERVIÇO:")[1].strip()
                print(Fore.CYAN + f"Iniciando serviço: {servico}...")
                result = subprocess.call(f"net start {servico}", shell=True)
                if result == 0:
                    print(Fore.GREEN + f"[INICIADO] Serviço {servico} iniciado com sucesso.")
                else:
                    print(Fore.RED + f"[ERRO] Falha ao iniciar serviço {servico}. Verifique permissões.")
            else:
                caminho_exe = os.path.join(caminhoExe, proc)
                if os.path.exists(caminho_exe):
                    try:
                        subprocess.Popen(caminho_exe)
                        print(Fore.GREEN + f"[INICIADO] Processo crítico {proc} iniciado.")
                    except Exception as e:
                        print(Fore.RED + f"[ERRO] Falha ao iniciar {proc}: {str(e)}")
                else:
                    print(Fore.RED + f"[ERRO] Executável {proc} não encontrado em {caminhoExe}.")

else:
    print(Fore.GREEN + "Todos os processos críticos estão em execução.")

print('\\n' + Fore.MAGENTA + '-' * 42)
print(Fore.MAGENTA + '           RELATÓRIO FINAL')
print(Fore.MAGENTA + '-' * 42)

if faltando_servicos:
    print(Fore.RED + "Serviços faltando:")
    for s in faltando_servicos:
        print(f" - {s}")
else:
    print(Fore.GREEN + "Todos os serviços foram encontrados.")

if faltando_arquivos:
    print(Fore.RED + "\\nArquivos .exe faltando:")
    for a in faltando_arquivos:
        print(f" - {a}")
else:
    print(Fore.GREEN + f"Todos os arquivos .exe estão presentes em {caminhoExe}.")

if processos_nao_rodando:
    print(Fore.YELLOW + "\\nProcessos que NÃO estão rodando:")
    for p in processos_nao_rodando:
        print(f" - {p}")
else:
    print(Fore.GREEN + "Todos os processos estão em execução.")

if processos_criticos_parados:
    print(Fore.RED + "\\nALERTA: Processos críticos NÃO estão rodando:")
    for c in processos_criticos_parados:
        print(f" - {c}")

if faltando_fbclient:
    print(Fore.YELLOW + "\\nfbclient.dll estava faltando e foi copiado (se possível).")
else:
    print(Fore.GREEN + "fbclient.dll encontrado em todas as pastas.")

input("\\nPressione ENTER para sair...")
""")

    os.system(f'start cmd /k python "{script_path}"')

def main():
    """Permite rodar diretamente pelo .exe"""
    verificar_gplus()


if __name__ == "__main__":
    main()    