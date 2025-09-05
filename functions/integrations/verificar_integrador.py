import win32print
import win32api
from colorama import init, Fore, Style
from tkinter import messagebox, simpledialog
from tkinter import messagebox
from datetime import datetime
from bs4 import BeautifulSoup


def verificar_integrador(e=None):
    import subprocess
    import os
    from tkinter import messagebox
    
    exes_criticos = ["GpIfood.exe", "Integrador.exe", "GpToGo.exe"]
    caminho_gplus = r"C:\Gplus"
    processos_travados = []
    processos_nao_rodando = []
    
    # Verificação dos processos
    for exe in exes_criticos:
        try:
            # Verifica se o processo está rodando (usando codificação 'latin-1' para evitar problemas)
            output = subprocess.check_output(f'tasklist /FI "IMAGENAME eq {exe}"', shell=True).decode('latin-1')
            if exe.lower() in output.lower():
                # Verifica se está respondendo
                try:
                    pid_output = subprocess.check_output(f'tasklist /FI "IMAGENAME eq {exe}" /NH /FO CSV', shell=True).decode('latin-1')
                    pid = pid_output.split(',')[1].strip('"')
                    subprocess.check_output(f'tasklist /FI "PID eq {pid}" /FI "STATUS eq RUNNING"', shell=True).decode('latin-1')
                except:
                    processos_travados.append(exe)
            else:
                processos_nao_rodando.append(exe)
        except subprocess.CalledProcessError:
            processos_nao_rodando.append(exe)

    # Se houver processos problemáticos, perguntar se deseja reiniciar
    if processos_travados or processos_nao_rodando:
        mensagem = "Os seguintes processos precisam de atenção:\n\n"
        mensagem += "\n".join([f"- {exe} (Travado)" for exe in processos_travados])
        mensagem += "\n" if processos_travados else ""
        mensagem += "\n".join([f"- {exe} (Não está rodando)" for exe in processos_nao_rodando])
        mensagem += "\n\nDeseja reiniciar estes processos?"
        
        resposta = messagebox.askyesno("Processos Críticos", mensagem)
        
        if resposta:
            for exe in processos_travados + processos_nao_rodando:
                try:
                    # Tenta encerrar o processo se estiver travado
                    if exe in processos_travados:
                        subprocess.call(f'taskkill /f /im "{exe}"', shell=True)
                    
                    # Inicia o processo novamente
                    caminho_exe = os.path.join(caminho_gplus, exe)
                    subprocess.Popen(caminho_exe)
                    messagebox.showinfo("Sucesso", f"{exe} reiniciado com sucesso!")
                except Exception as err:
                    messagebox.showerror("Erro", f"Falha ao reiniciar {exe}:\n{str(err)}")
    else:
        messagebox.showinfo("Status", "Todos os processos críticos estão rodando normalmente.")

def main():
    """Permite rodar diretamente pelo .exe"""
    verificar_integrador()


if __name__ == "__main__":
    main()        