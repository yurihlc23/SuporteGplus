import flet as ft
from .erro_0bcb import erro_0bcb
from .erro_11b import erro_11b
from .erro_709 import erro_709
from .spooler import spooler
from .verificar_impressora import verificar_impressora


def criar_pagina():
    return ft.Column(
        controls=[
            ft.ElevatedButton(
                "🖨️ Verificar Impressora",
                on_click=verificar_impressora,
                tooltip="Lista impressoras instaladas e conectadas.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "🛠️ Corrigir erro 0x0000011b",
                on_click=erro_11b,
                tooltip="Corrige erro de impressão em rede (0x0000011b).",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "🛠️ Corrigir erro 0x00000bcb",
                on_click=erro_0bcb,
                tooltip="Corrige erro de impressão (0x00000bcb).",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "🛠️ Corrigir erro 0x00000709",
                on_click=erro_709,
                tooltip="Corrige erro de impressora padrão (0x00000709).",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "♻️ Reiniciar Spooler",
                on_click=spooler,
                tooltip="Reinicia o serviço de spooler de impressão.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
        ],
        spacing=20,
        scroll="auto"
    )
