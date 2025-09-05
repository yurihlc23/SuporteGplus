import flet as ft
import subprocess
import os
from tkinter import messagebox, simpledialog
from utils.processos import executar_comando
from utils.rede import obter_ip_local_real
from utils.logger import logger, log_function_call


@log_function_call
def verificar_conexao(e):
    """Verifica conectividade com a internet"""
    try:
        logger.info("Verificando conectividade com a internet")
        os.system('start cmd /k "ping www.google.com -n 2"')
        response = os.system("ping www.google.com -n 2 >nul")
        
        if response == 0:
            logger.info("Conectividade: Conectado à internet")
            messagebox.showinfo("Conectividade", "Conectado à internet.")
        else:
            logger.warning("Conectividade: Sem conexão com a internet")
            messagebox.showwarning("Conectividade", "Sem conexão com a internet.")
    except Exception as ex:
        logger.error("Erro ao verificar conectividade", exc_info=True)
        messagebox.showerror("Erro", f"Falha ao verificar conectividade:\n{str(ex)}")