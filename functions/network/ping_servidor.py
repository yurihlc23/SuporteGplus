import flet as ft
import subprocess
import os
from tkinter import messagebox, simpledialog
from utils.processos import executar_comando
from utils.rede import obter_ip_local_real
from utils.logger import logger, log_function_call

@log_function_call
def ping_servidor(e):
    """Executa ping para um servidor específico"""
    try:
        logger.info("Solicitando ping para servidor")
        ip_local = obter_ip_local_real()
        logger.debug(f"IP local obtido: {ip_local}")
        
        alvo = simpledialog.askstring("Ping", f"Seu IP local: {ip_local}\n\nDigite o IP ou nome do servidor para testar:")
        
        if alvo:
            logger.info(f"Executando ping para: {alvo}")
            executar_comando(f"echo Seu IP local: {ip_local} && ping {alvo}")
            logger.info(f"Ping para {alvo} iniciado")
        else:
            logger.info("Ping cancelado pelo usuário")
    except Exception as ex:
        logger.error("Erro ao executar ping", exc_info=True)
        messagebox.showerror("Erro", f"Falha ao executar ping:\n{str(ex)}")