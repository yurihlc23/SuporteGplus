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

def verificar_certificado(e):
    script_path = os.path.join(os.path.dirname(__file__), "verificar_certificado_temp.bat")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write("""@echo off
        echo ------------------------------------------
        echo VERIFICANDO CERTIFICADO DIGITAL...
        echo ------------------------------------------
        certutil -store my
        echo.
        echo Tentando acessar SEFAZ via curl (se instalado)...
        where curl >nul 2>&1
        if %errorlevel%==0 (
            curl -v https://www.nfe.fazenda.sp.gov.br >nul 2>&1 && echo Conexao com SEFAZ ok. || echo Falha ao conectar SEFAZ.
        ) else (
            echo [AVISO] curl nao instalado.
        )
        pause
        """)
    os.system(f'start cmd /k "{script_path}"')

    repetir = messagebox.askyesno("Repetir Verificação", "Deseja verificar o certificado novamente?")
    if repetir:
        verificar_certificado()