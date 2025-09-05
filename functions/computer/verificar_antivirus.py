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
def verificar_antivirus(e=None):
    """Verifica antivírus instalados no sistema"""
    try:
        logger.info("Verificando antivírus instalados")
        os.system('start cmd /k "wmic /namespace:\\\\root\\SecurityCenter2 path AntiVirusProduct get displayName /value"')
        resultado = subprocess.getoutput('wmic /namespace:\\\\root\\SecurityCenter2 path AntiVirusProduct get displayName /value')
        
        if "DisplayName" in resultado:
            logger.info(f"Antivírus detectado: {resultado}")
            messagebox.showinfo("Antivírus", resultado)
        else:
            logger.warning("Nenhum antivírus detectado pelo Windows Security Center")
            messagebox.showwarning("Antivírus", "Nenhum antivírus detectado pelo Windows.")
            
    except Exception as ex:
        logger.error("Erro ao verificar antivírus", exc_info=True)
        messagebox.showerror("Erro", f"Falha ao verificar antivírus:\n{str(ex)}")