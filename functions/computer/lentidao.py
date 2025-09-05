import win32print
import win32api
import os
import subprocess
from colorama import init, Fore, Style
from tkinter import messagebox, simpledialog
from tkinter import messagebox
from datetime import datetime
from bs4 import BeautifulSoup
from utils.admin import verificar_senha
from utils.logger import logger, log_function_call

@log_function_call
def lentidao(e=None):
    """Executa verificação SFC para detectar problemas de lentidão"""
    try:
        logger.info("Iniciando verificação SFC para lentidão")
        os.system('start cmd /k "sfc /scannow"')
        resultado = subprocess.getoutput("sfc /scannow")
        
        # Analisar resultado do SFC
        if "violações de integridade" in resultado.lower() or "corruption" in resultado.lower():
            logger.warning("SFC encontrou problemas de integridade")
            nivel_problema = "ALERTA: Problemas encontrados"
        else:
            logger.info("SFC não encontrou problemas de integridade")
            nivel_problema = "Nenhum problema encontrado"
        
        messagebox.showinfo(
            "Lentidão", 
            f"Verificação SFC executada.\n"
            f"Status: {nivel_problema}\n\n"
            f"Resultado:\n{resultado}\n\n"
            "Lembre-se de limpar arquivos temporários manualmente se necessário."
        )
        logger.info("Verificação SFC concluída")
        
    except Exception as ex:
        logger.error("Erro ao executar verificação SFC", exc_info=True)
        messagebox.showerror("Erro", f"Falha ao executar verificação SFC:\n{str(ex)}")