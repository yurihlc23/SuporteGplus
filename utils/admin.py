import flet as ft
import requests 
import tkinter as tk
import tempfile
import subprocess
import os
import ctypes
import socket
import win32print
import win32api
from colorama import init, Fore, Style
from tkinter import messagebox, simpledialog
from tkinter import messagebox
from datetime import datetime
from bs4 import BeautifulSoup


def verificar_senha(padrao="47587"):
    """Solicita senha e verifica se corresponde à padrão"""
    tentativas = 3
    while tentativas > 0:
        senha = simpledialog.askstring(
            "Autenticação", 
            f"Digite a senha de administração (tentativas restantes: {tentativas}):",
            show='*'
        )
        
        if senha is None:  # Usuário cancelou
            return False
        if senha == padrao:
            return True
        
        tentativas -= 1
        messagebox.showwarning("Senha incorreta", f"Senha incorreta. Tentativas restantes: {tentativas}")
    
    messagebox.showerror("Acesso bloqueado", "Número máximo de tentativas excedido.")
    return False

def is_admin():
    """Verifica se o script está sendo executado como administrador"""
    try:
        import ctypes
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False