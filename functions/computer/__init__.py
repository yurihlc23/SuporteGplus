import flet as ft
from .informacoes_sistema import informacoes_sistema
from .lentidao import lentidao
from .reiniciar import reiniciar
from .verificar_antivirus import verificar_antivirus
from .visualizar_logs import visualizar_logs


def criar_pagina():
    return ft.Column(
        controls=[
            ft.ElevatedButton(
                text="🔁 Reiniciar Computador",
                on_click=lambda e: reiniciar(),
                tooltip="Reinicia o computador imediatamente.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                text="🐢 Verificar Lentidão",
                on_click=lambda e: lentidao(),
                tooltip="Executa verificação SFC para detectar arquivos corrompidos.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                text="🛡️ Verificar Antivírus Instalado",
                on_click=lambda e: verificar_antivirus(),
                tooltip="Mostra o antivírus detectado pelo Windows.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                text="ℹ️ Informações do Sistema",
                on_click=lambda e: informacoes_sistema(),
                tooltip="Exibe informações detalhadas do sistema.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                text="📜 Visualizar Logs",
                on_click=lambda e: visualizar_logs(),
                tooltip="Exibe logs recentes do sistema.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
        ],
        spacing=20,
        scroll="auto"
    )
