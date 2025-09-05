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


def verificar_ifood_status(e=None):
    """Verifica o status dos serviços do iFood e da loja específica."""
    import os
    import requests
    import tkinter as tk
    from tkinter import messagebox, simpledialog, ttk
    from datetime import datetime

    def testar_endpoint(url, nome):
        try:
            inicio = datetime.now()
            resposta = requests.get(url, timeout=10)
            tempo_resposta = (datetime.now() - inicio).total_seconds()
            
            if resposta.status_code == 200:
                return ("✅ Operacional", f"Tempo: {tempo_resposta:.2f}s", "green")
            else:
                return (f"⚠️ Instável (HTTP {resposta.status_code})", "", "orange")
        except requests.exceptions.Timeout:
            return ("❌ Timeout (sem resposta)", "", "red")
        except Exception as e:
            return (f"❌ Erro: {str(e)}", "", "red")

    def obter_token():
        """Tenta obter o token do arquivo .tar ou pede manualmente"""
        # Primeiro tenta encontrar no arquivo .tar
        caminho_gplus = r"C:\Gplus"
        for arquivo in os.listdir(caminho_gplus):
            if arquivo.endswith(".tar"):
                try:
                    with open(os.path.join(caminho_gplus, arquivo), "r") as f:
                        for linha in f:
                            if linha.startswith("access_token="):
                                return linha.split("=")[1].strip()
                except Exception as e:
                    print(f"Erro ao ler arquivo .tar: {e}")

        # Se não encontrou, pede manualmente
        token = simpledialog.askstring(
            "Token do iFood",
            "Token não encontrado no arquivo .tar\n\n"
            "Por favor, insira manualmente o access_token do iFood:",
            show='*'
        )
        
        return token if token else None

    def verificar_status_loja():
        """Verifica o status de abertura da loja específica"""
        token = obter_token()
        if not token:
            messagebox.showwarning("Aviso", "Operação cancelada - Token não fornecido")
            return

        merchant_id = simpledialog.askstring(
            "ID da Loja", 
            "Token válido encontrado!\n\nDigite o merchant_id da loja:"
        )
        if not merchant_id:
            return

        try:
            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            }
            url = f"https://merchant-api.ifood.com.br/merchant/v1.0/merchants/{merchant_id}/status"
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            status = response.json().get("status", "DESCONHECIDO")
            cor = "green" if status == "OPEN" else "red"
            texto_status = "ABERTA" if status == "OPEN" else "FECHADA" if status == "CLOSED" else status
            
            # Criar nova janela para mostrar o resultado detalhado
            janela_status = tk.Toplevel()
            janela_status.title(f"Status da Loja {merchant_id}")
            janela_status.geometry("400x200")
            
            tk.Label(
                janela_status,
                text=f"Status da Loja {merchant_id}:",
                font=("Arial", 12, "bold"),
                pady=10
            ).pack()
            
            tk.Label(
                janela_status,
                text=texto_status,
                font=("Arial", 24, "bold"),
                fg=cor,
                pady=20
            ).pack()
            
            # Botão para ver mais detalhes
            def mostrar_detalhes():
                detalhes = f"Token usado: {token[:15]}...\n\nResposta completa:\n{response.text}"
                messagebox.showinfo("Detalhes Técnicos", detalhes)
                
            tk.Button(
                janela_status,
                text="🔍 Ver Detalhes Técnicos",
                command=mostrar_detalhes
            ).pack(pady=10)

        except requests.exceptions.HTTPError as e:
            messagebox.showerror(
                "Erro na API",
                f"Falha ao verificar status:\nHTTP {e.response.status_code}\n\n"
                f"Verifique:\n1. Se o token ainda é válido\n2. Se o merchant_id está correto"
            )
        except Exception as e:
            messagebox.showerror(
                "Erro", 
                f"Falha ao verificar status da loja:\n{str(e)}"
            )

    # Configuração da janela principal
    janela = tk.Tk()
    janela.title("Status iFood - Verificação Completa")
    janela.geometry("650x550")
    janela.configure(bg="white")

    # Frame com scroll
    main_frame = tk.Frame(janela, bg="white")
    main_frame.pack(fill="both", expand=True, padx=10, pady=10)

    canvas = tk.Canvas(main_frame, bg="white")
    scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="white")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Título
    tk.Label(
        scrollable_frame,
        text="📡 Status iFood",
        font=("Arial", 14, "bold"),
        bg="white"
    ).pack(pady=(0, 20))

    # Seção de status dos serviços
    tk.Label(
        scrollable_frame,
        text="Status dos Serviços iFood:",
        font=("Arial", 12, "bold"),
        bg="white"
    ).pack(anchor="w")

    # Verificar cada endpoint
    endpoints = [
        # ("API Principal", "https://marketplace.ifood.com.br"),
        ("Portal do Cliente", "https://merchant.ifood.com.br"),
        ("Portal do Parceiro", "https://parceiros.ifood.com.br"),
    ]

    for nome, url in endpoints:
        status, detalhes, cor = testar_endpoint(url, nome)
        
        frame = tk.Frame(scrollable_frame, bg="white")
        frame.pack(fill="x", pady=5, padx=10)
        
        tk.Label(
            frame,
            text=nome,
            font=("Arial", 10),
            bg="white",
            width=25,
            anchor="w"
        ).pack(side="left")
        
        tk.Label(
            frame,
            text=status,
            font=("Arial", 10, "bold"),
            fg=cor,
            bg="white",
            width=25,
            anchor="w"
        ).pack(side="left")
        
        if detalhes:
            tk.Label(
                frame,
                text=detalhes,
                font=("Arial", 9),
                bg="white",
                anchor="w"
            ).pack(side="left")

    # Seção de verificação da loja
    tk.Label(
        scrollable_frame,
        text="\nVerificação Específica da Loja:",
        font=("Arial", 12, "bold"),
        bg="white"
    ).pack(anchor="w", pady=(20, 10))

    tk.Label(
        scrollable_frame,
        text="Esta função verifica se sua loja está marcada como aberta no iFood",
        font=("Arial", 9),
        bg="white",
        wraplength=500
    ).pack(anchor="w", padx=10)

    btn_frame = tk.Frame(scrollable_frame, bg="white")
    btn_frame.pack(pady=15)

    # tk.Button(
    #     btn_frame,
    #     text="🏪 Verificar Status da Minha Loja",
    #     command=verificar_status_loja,
    #     bg="#FF7B00",
    #     fg="white",
    #     font=("Arial", 10, "bold"),
    #     padx=10,
    #     pady=10
    # ).pack(side="left", padx=5)

    # Botões de controle
    control_frame = tk.Frame(janela, bg="white")
    control_frame.pack(fill="x", pady=10)

    tk.Button(
        control_frame,
        text="🏪 Verificar Status da Loja",
        command=verificar_status_loja,
        bg="#FF7B00",
        fg="white"
    ).pack(side="left", padx=10)

    tk.Button(
        control_frame,
        text="🔄 Atualizar Tudo",
        command=lambda: [janela.destroy(), verificar_ifood_status()],
        bg="#4CAF50",
        fg="white"
    ).pack(side="left", padx=10)

    tk.Button(
        control_frame,
        text="❌ Fechar",
        command=janela.destroy,
        bg="#f44336",
        fg="white"
    ).pack(side="right", padx=10)

    janela.mainloop()

def main():
    """Permite rodar diretamente pelo .exe"""
    verificar_ifood_status()


if __name__ == "__main__":
    main()    