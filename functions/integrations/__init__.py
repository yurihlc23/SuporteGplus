import flet as ft
from .verificar_integrador import verificar_integrador
from .status_ifood import verificar_ifood_status
from .status_shipay import verificar_shipay_status


def criar_pagina():
    return ft.Column(
        controls=[
            ft.ElevatedButton(
                "🔄 Verificar Integradores",
                on_click=verificar_integrador,
                tooltip="Verifica e reinicia GpIfood, Integrador e GpToGo.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "📡 Verificar Status iFood",
                on_click=verificar_ifood_status,
                tooltip="Consulta status dos serviços e loja iFood.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "🚀 Verificar Status Shipay",
                on_click=verificar_shipay_status,
                tooltip="Consulta status dos serviços e loja Shipay.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            )
        ],
        spacing=20,
        scroll="auto"
    )
