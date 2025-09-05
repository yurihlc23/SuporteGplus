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


def spooler(e):
    os.system('start cmd /k "net stop spooler && net start spooler"')
    resultado = subprocess.getoutput("sc query spooler")
    messagebox.showinfo("Spooler", f"Spooler reiniciado com sucesso.\n\n{resultado}")  