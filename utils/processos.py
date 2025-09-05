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


def executar_comando(comando):
    os.system(f'start cmd /k "{comando}"')
    resultado = subprocess.getoutput(comando)
    messagebox.showinfo("Resultado", resultado)