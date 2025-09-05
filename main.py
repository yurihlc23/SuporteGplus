import flet as ft

# Importando as páginas de cada módulo
from functions.computer import criar_pagina as computer_pagina
from functions.integrations import criar_pagina as integrations_computer
from functions.network import criar_pagina as network_pagina
from functions.printer import criar_pagina as printer_pagina
from functions.system import criar_pagina as system_pagina
from functions.tax import criar_pagina as tax_pagina


def main(page: ft.Page):
    page.title = "Suporte Gplus"
    page.theme_mode = "dark"
    page.window_width = 900
    page.window_height = 700
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Alternar tema
    def mudar_tema(e):
        if page.theme_mode == "dark":
            page.theme_mode = "light"
        else:
            page.theme_mode = "dark"
        page.update()

    # Switch para alternar tema
    switch_tema = ft.Switch(
        label="🌙 / 🌞",
        value=False,
        on_change=mudar_tema
    )

    # Título principal centralizado
    titulo_principal = ft.Container(
        content=ft.Text(
            "SUPORTE GPLUS SISTEMAS",
            size=40,  # 🔹 aumentado
            weight=ft.FontWeight.BOLD,
            color="#FF7B00",
        ),
        alignment=ft.alignment.center,
        width=page.window_width,
        padding=10,
    )

    # Tabs principais (com fonte maior)
    tabs = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        expand=1,
        tabs=[
            ft.Tab(
                tab_content=ft.Text("🖥️ Computador", size=20, color="#FF7B00", weight=ft.FontWeight.BOLD),
                content=computer_pagina()
            ),
            ft.Tab(
                tab_content=ft.Text("🌐 Rede", size=20, color="#FF7B00", weight=ft.FontWeight.BOLD),
                content=network_pagina()
            ),
            ft.Tab(
                tab_content=ft.Text("🖨️ Impressoras", size=20, color="#FF7B00", weight=ft.FontWeight.BOLD),
                content=printer_pagina()
            ),
            ft.Tab(
                tab_content=ft.Text("⚙️ Sistema", size=20, color="#FF7B00", weight=ft.FontWeight.BOLD),
                content=system_pagina()
            ),
            ft.Tab(
                tab_content=ft.Text("📡 Integradores", size=20, color="#FF7B00", weight=ft.FontWeight.BOLD),
                content=integrations_computer()
            ),
            ft.Tab(
                tab_content=ft.Text("💳 Fiscal", size=20, color="#FF7B00", weight=ft.FontWeight.BOLD),
                content=tax_pagina()
            ),
        ],
    )

    page.add(
        titulo_principal,
        ft.Row([switch_tema], alignment=ft.MainAxisAlignment.END),
        tabs
    )


if __name__ == "__main__":
    ft.app(target=main)
