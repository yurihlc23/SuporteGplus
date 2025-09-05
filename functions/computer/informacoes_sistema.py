import win32print
import win32api
from colorama import init, Fore, Style
import os
import subprocess
from tkinter import messagebox, simpledialog
from tkinter import messagebox
from datetime import datetime
from bs4 import BeautifulSoup
from utils.admin import verificar_senha
from utils.logger import logger, log_function_call

@log_function_call
def informacoes_sistema(e=None):
    """Exibe informações detalhadas do sistema"""
    try:
        logger.info("Coletando informações do sistema")
        
        # Coletar informações básicas do sistema
        info_sistema = []
        
        # Informações do Windows
        try:
            versao_windows = subprocess.getoutput('ver')
            info_sistema.append(f"Windows: {versao_windows}")
        except:
            info_sistema.append("Windows: Informação não disponível")
        
        # Arquitetura do sistema
        info_sistema.append(f"Arquitetura: {os.environ.get('PROCESSOR_ARCHITECTURE', 'Desconhecida')}")
        
        # Memória - verifica tanto em português quanto inglês
        try:
            memoria_output = subprocess.getoutput('systeminfo')
            # Tenta encontrar em português primeiro
            if "Memória Física Total" in memoria_output:
                for linha in memoria_output.split('\n'):
                    if "Memória Física Total" in linha:
                        info_sistema.append(f"Memória: {linha.strip()}")
                        break
            # Se não encontrar em português, tenta em inglês
            elif "Total Physical Memory" in memoria_output:
                for linha in memoria_output.split('\n'):
                    if "Total Physical Memory" in linha:
                        info_sistema.append(f"Memória: {linha.strip()}")
                        break
            else:
                info_sistema.append("Memória: Informação não disponível")
        except:
            info_sistema.append("Memória: Informação não disponível")
        
        # Espaço em disco - corrigindo a formatação
        try:
            # Comando mais confiável para obter espaço em disco
            disco_output = subprocess.getoutput('wmic logicaldisk where "DeviceID=\'C:\'" get Size,FreeSpace /format:value')
            lines = disco_output.strip().split('\n')
            
            free_space = None
            total_size = None
            
            for line in lines:
                if 'FreeSpace=' in line:
                    free_space = int(line.split('=')[1].strip())
                elif 'Size=' in line:
                    total_size = int(line.split('=')[1].strip())
            
            if free_space is not None and total_size is not None:
                # Converter bytes para GB
                free_gb = free_space / (1024**3)
                total_gb = total_size / (1024**3)
                used_gb = total_gb - free_gb
                
                info_sistema.append(f"Disco C: \nTotal: {total_gb:.2f} GB, \nLivre: {free_gb:.2f} GB, \nUsado: {used_gb:.2f} GB")
            else:
                info_sistema.append("Disco C: Informação não disponível")
                
        except Exception as disk_error:
            info_sistema.append(f"Disco: Erro ao obter informações - {str(disk_error)}")
        
        # Exibir informações
        mensagem = "Informações do Sistema:\n\n" + "\n".join(info_sistema)
        messagebox.showinfo("Informações do Sistema", mensagem)
        logger.info("Informações do sistema exibidas")
        
    except Exception as ex:
        logger.error("Erro ao coletar informações do sistema", exc_info=True)
        messagebox.showerror("Erro", f"Falha ao coletar informações do sistema:\n{str(ex)}")