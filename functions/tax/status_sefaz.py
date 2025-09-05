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


def verificar_sefaz_status(e=None):
    import requests
    import tkinter as tk
    from tkinter import messagebox

    urls = [
        ("SEFAZ SP", "https://www.nfe.fazenda.sp.gov.br"),
        ("SEFAZ RS", "https://www.sefaz.rs.gov.br")
    ]

    resultados = []

    for nome, url in urls:
        try:
            r = requests.get(url, timeout=10)
            if r.status_code == 200:
                resultados.append((nome, "Operante", "green"))
            else:
                resultados.append((nome, f"Instável (HTTP {r.status_code})", "orange"))
        except requests.RequestException:
            resultados.append((nome, "Fora do Ar", "red"))

    janela = tk.Tk()
    janela.title("Status SEFAZ")
    janela.geometry("400x200")
    janela.configure(bg="white")

    tk.Label(janela, text="📡 Status SEFAZ", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    for nome, status, cor in resultados:
        tk.Label(janela, text=f"{nome}: {status}", font=("Arial", 12, "bold"), fg=cor, bg="white").pack(pady=5)

    tk.Button(janela, text="Fechar", command=janela.destroy).pack(pady=10)
    janela.mainloop()