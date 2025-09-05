# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('functions', 'functions'),
        ('utils', 'utils'),
        ('logs', 'logs'),  # Incluir pasta de logs vazia
        ('icone.ico', '.'),  # Incluir o ícone na raiz do executável
    ],
    hiddenimports=[
        'flet', 'requests', 'tkinter', 'tempfile', 'subprocess', 'os', 
        'ctypes', 'socket', 'win32print', 'win32api', 'colorama', 
        'datetime', 'bs4', 'concurrent.futures', 'asyncio',
        'BeautifulSoup',  # Adicionando BeautifulSoup explicitamente
        'functions.computador', 'functions.rede', 'functions.fiscal',
        'functions.impressora', 'functions.gplus', 'functions.integracoes',
        'utils.logger',  # Adicionando módulos personalizados
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='SuporteGplus',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # Sem console (aplicação GUI)
    icon='icone.ico',  # Caminho para o ícone
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
