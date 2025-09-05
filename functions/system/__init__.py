import flet as ft
from .verificar_gplus import verificar_gplus
from .encerrar_processos_gplus import encerrar_processos_gplus
from .descorromper_gplus import descorromper_gplus
from .restaurar_banco_gplus import restaurar_banco_gplus


def criar_pagina():
    return ft.Column(
        controls=[
            ft.ElevatedButton(
                "✅ Verificação GPLUS",
                on_click=verificar_gplus,
                tooltip="Verifica serviços, arquivos e processos do GPlus.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "🚫 Encerrar processos GPLUS",
                on_click=encerrar_processos_gplus,
                tooltip="Encerra todos os processos GPlus e Firebird.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "🔧 Descorromper Banco",
                on_click=descorromper_gplus,
                tooltip="Repara banco de dados corrompido.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "♻️ Restaurar Banco",
                on_click=restaurar_banco_gplus,
                tooltip="Restaura backup do banco de dados.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
        ],
        spacing=20,
        scroll="auto"
    )
