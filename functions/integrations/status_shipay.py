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


def verificar_shipay_status(e=None):
    import requests
    import tkinter as tk
    from tkinter import messagebox

    def consultar_componentes():
        try:
            url = "https://shipay.instatus.com/v2/components.json"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return data.get("components", [])
            else:
                messagebox.showwarning("Erro", f"Erro HTTP {response.status_code} ao consultar o status da Shipay.")
                return []
        except Exception as ex:
            messagebox.showerror("Erro", f"Erro ao acessar o status da Shipay:\n{str(ex)}")
            return []

    def exibir_componentes():
        for widget in scrollable_frame.winfo_children():
            widget.destroy()

        componentes = consultar_componentes()
        if not componentes:
            return

        status_legenda = {
            "OPERATIONAL": "Operacional",
            "DEGRADED_PERFORMANCE": "Desempenho Degradado",
            "PARTIAL_OUTAGE": "Falha Parcial",
            "MAJOR_OUTAGE": "Fora do Ar"
        }

        status_cores_bg = {
            "OPERATIONAL": "#c8f7c5",     # verde claro
            "MAJOR_OUTAGE": "#f7c5c5",     # vermelho claro
            "PARTIAL_OUTAGE": "#f7e3b5",   # amarelo claro
            "DEGRADED_PERFORMANCE": "#f7e3b5",  # amarelo claro
        }

        status_cores_fg = {
            "OPERATIONAL": "green",
            "MAJOR_OUTAGE": "red",
            "PARTIAL_OUTAGE": "orange",
            "DEGRADED_PERFORMANCE": "orange"
        }

        for comp in componentes:
            grupo = comp.get("group")
            grupo_nome = grupo.get("name") if grupo else comp.get("name", "Desconhecido")
            status_raw = comp.get("status", "UNKNOWN").upper()
            status_traduzido = status_legenda.get(status_raw, status_raw)

            cor_bg = status_cores_bg.get(status_raw, "#e0e0e0")
            cor_fg = status_cores_fg.get(status_raw, "black")

            linha_frame = tk.Frame(scrollable_frame, bg="white")
            linha_frame.pack(fill="x", pady=2)

            tk.Label(linha_frame,
                     text=f"{grupo_nome}: ",
                     font=("Arial", 12),
                     bg="white",
                     anchor="w").pack(side="left")

            tk.Label(linha_frame,
                     text=status_traduzido,
                     font=("Arial", 12, "bold"),
                     fg=cor_fg,
                     bg=cor_bg,
                     padx=5,
                     pady=2).pack(side="left")

    # Janela principal
    janela = tk.Tk()
    janela.title("Status Shipay")
    janela.geometry("600x800")
    janela.configure(bg="white")

    tk.Label(janela, text="📡 Status das Operações Shipay", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    # Frame com rolagem
    frame_container = tk.Frame(janela)
    frame_container.pack(fill="both", expand=True, padx=10, pady=5)

    canvas = tk.Canvas(frame_container, bg="white", highlightthickness=0)
    scrollbar = tk.Scrollbar(frame_container, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="white")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Botões
    botoes_frame = tk.Frame(janela, bg="white")
    botoes_frame.pack(pady=10)

    tk.Button(botoes_frame, text="🔄 Atualizar Status", command=exibir_componentes).pack(side="left", padx=5)
    tk.Button(botoes_frame, text="❌ Fechar", command=janela.destroy).pack(side="left", padx=5)

    # Primeira exibição
    exibir_componentes()

    janela.mainloop()

def main():
    """Permite rodar diretamente pelo .exe"""
    verificar_shipay_status()


if __name__ == "__main__":
    main()    