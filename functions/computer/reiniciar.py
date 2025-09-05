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
def reiniciar(e=None):
    """Solicita confirmação antes de reiniciar o computador"""
    # Pergunta de confirmação
    confirmacao = messagebox.askyesno(
        "Confirmar Reinício",
        "⚠️ ATENÇÃO: Isso reiniciará o computador IMEDIATAMENTE!\n\n"
        "Todas as aplicações não salvas serão fechadas.\n\n"
        "Deseja realmente reiniciar agora?",
        icon='warning'
    )
    
    if confirmacao:
        try:
            logger.warning("Reiniciando computador - ação solicitada pelo usuário")
            os.system('shutdown /r /t 0')
            # Mensagem adicional (será visto apenas se o shutdown falhar)
            messagebox.showinfo("Reiniciando", "O computador está sendo reiniciado...")
            logger.info("Comando de reinicialização executado")
        except Exception as e:
            logger.error("Falha ao reiniciar o computador", exc_info=True)
            messagebox.showerror("Erro", f"Não foi possível reiniciar o computador:\n{str(e)}")
    else:
        logger.info("Reinicialização cancelada pelo usuário")