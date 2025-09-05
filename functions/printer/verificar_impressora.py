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

def verificar_impressora(e):
    try:
        # Lista as impressoras
        impressoras = [printer[2] for printer in win32print.EnumPrinters(2)]
        if not impressoras:
            messagebox.showwarning("Impressoras", "Nenhuma impressora encontrada.")
            return

        escolha = simpledialog.askstring(
            "Escolher Impressora",
            "Escolha uma impressora:\n\n" + "\n".join(f"{i+1}. {nome}" for i, nome in enumerate(impressoras))
        )

        if not escolha:
            return

        try:
            indice = int(escolha) - 1
            if indice < 0 or indice >= len(impressoras):
                messagebox.showerror("Erro", "Número inválido.")
                return
            nome_impressora = impressoras[indice]
        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido.")
            return

        # Criar conteúdo do teste
        conteudo = (
            "******** Página de Teste Python ********\n\n"
            f"Impressora: {nome_impressora}\n"
            f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n"
            "----------------------------------------\n"
            "Se você está vendo esta página, a impressora está funcionando.\n"
        )

        # Criar arquivo temporário
        with tempfile.NamedTemporaryFile(delete=False, suffix=".txt", mode="w", encoding="utf-8") as temp_file:
            temp_file.write(conteudo)
            caminho_arquivo = temp_file.name

        # Abrir impressora e criar job manualmente
        handle = win32print.OpenPrinter(nome_impressora)
        try:
            hJob = win32print.StartDocPrinter(handle, 1, ("Pagina de Teste Python", None, "RAW"))
            win32print.StartPagePrinter(handle)

            with open(caminho_arquivo, "rb") as f:
                win32print.WritePrinter(handle, f.read())

            win32print.EndPagePrinter(handle)
            win32print.EndDocPrinter(handle)

            messagebox.showinfo("Sucesso", f"Página de teste enviada com sucesso para: {nome_impressora}")

        finally:
            win32print.ClosePrinter(handle)

    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao imprimir.\n\nVerifique:\n- Conexão da impressora\n- Drivers\n\nErro:\n{e}")