import flet as ft
from .checklist_rede import checklist_rede
from .flush_dns import flush_dns
from .ping_servidor import ping_servidor
from .verificar_conexao import verificar_conexao


def criar_pagina():
    return ft.Column(
        controls=[
            ft.ElevatedButton(
                "📋 Checklist de Rede",
                on_click=checklist_rede,
                tooltip="Mostra detalhes da configuração de rede.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "🌐 Flush DNS",
                on_click=flush_dns,
                tooltip="Limpa o cache DNS do sistema.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "📶 Ping Servidor",
                on_click=ping_servidor,
                tooltip="Faz ping para um IP ou hostname informado.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
            ft.ElevatedButton(
                "📡 Verificar Internet",
                on_click=verificar_conexao,
                tooltip="Verifica a conexão com a internet.",
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(size=16, weight=ft.FontWeight.BOLD)
                ),
            ),
        ],
        spacing=20,
        scroll="auto"
    )
