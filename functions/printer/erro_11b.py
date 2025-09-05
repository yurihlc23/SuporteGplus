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


def erro_11b(e):
    os.system('start cmd /k reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Print" /v RpcAuthnLevelPrivacyEnabled /t REG_DWORD /d 0 /f')
    resultado = subprocess.getoutput('reg query "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Print" /v RpcAuthnLevelPrivacyEnabled')
    messagebox.showinfo("Erro 0x0000011b", f"Corrigido com sucesso!\n\n{resultado}")