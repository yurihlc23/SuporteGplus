import win32print
import win32api
import os
from colorama import init, Fore, Style
from tkinter import messagebox, simpledialog
from tkinter import messagebox
from datetime import datetime
from bs4 import BeautifulSoup
from utils.admin import verificar_senha
from utils.logger import logger, log_function_call


@log_function_call
def visualizar_logs(e=None):
    """Abre o explorador para visualizar arquivos de log da aplicação"""
    try:
        log_dir = "logs"
        if not os.path.exists(log_dir):
            logger.info("Nenhum arquivo de log encontrado")
            messagebox.showinfo("Logs", "Nenhum arquivo de log encontrado.")
            return
        
        # Abrir explorer na pasta de logs
        os.system(f'explorer "{os.path.abspath(log_dir)}"')
        logger.info("Pasta de logs aberta no explorador de arquivos")
        
    except Exception as ex:
        logger.error("Erro ao abrir pasta de logs", exc_info=True)
        messagebox.showerror("Erro", f"Falha ao abrir pasta de logs:\n{str(ex)}")