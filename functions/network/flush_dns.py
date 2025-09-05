import flet as ft
import subprocess
import os
from tkinter import messagebox, simpledialog
from utils.processos import executar_comando
from utils.rede import obter_ip_local_real
from utils.logger import logger, log_function_call


@log_function_call
def flush_dns(e):
    """Limpa o cache DNS do sistema"""
    try:
        logger.info("Executando flush DNS")
        executar_comando("ipconfig /flushdns")
        logger.info("Flush DNS executado com sucesso")
    except Exception as ex:
        logger.error("Erro ao executar flush DNS", exc_info=True)
        messagebox.showerror("Erro", f"Falha ao executar flush DNS:\n{str(ex)}")