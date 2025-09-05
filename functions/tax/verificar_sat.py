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

def verificar_sat(e):
    try:
        resultado = subprocess.check_output("sc query ecosat", shell=True, text=True)
        if "RUNNING" in resultado:
            messagebox.showinfo("SAT Fiscal", "O serviço do SAT está ativo e em execução.")
        else:
            messagebox.showwarning("SAT Fiscal", "O SAT não está em execução.\nVerifique a conexão e tente novamente.")
    except subprocess.CalledProcessError:
        messagebox.showerror(
            "SAT não encontrado",
            "O serviço do SAT não foi localizado.\n\nVerifique se o SAT está conectado ao computador.\n"
            "Caso esteja, tente desconectar e conectar novamente."
        )