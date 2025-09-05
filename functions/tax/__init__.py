import flet as ft
from .verificar_sat import verificar_sat
from .verificar_certificado import verificar_certificado
from .status_sefaz import verificar_sefaz_status


def criar_pagina():
    return ft.Column(
        controls=[
            ft.ElevatedButton(
                "📦 Verificar SAT",
                on_click=verificar_sat,
                tooltip="Verifica se o SAT está conectado e comunicando com SEFAZ.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "🔐 Verificar Certificado Digital",
                on_click=verificar_certificado,
                tooltip="Valida o certificado digital instalado.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "📡 Verificar Status SEFAZ",
                on_click=verificar_sefaz_status,
                tooltip="Consulta se os portais SEFAZ SP e RS estão operantes.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
        ],
        spacing=20,
        scroll="auto"
    )
