# utils/decorators.py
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
import functools
from .logger import logger

def log_function_call(func):
    """Decorator para logar chamadas de função"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            logger.debug(f"Iniciando função: {func.__name__}")
            result = func(*args, **kwargs)
            logger.debug(f"Função concluída: {func.__name__}")
            return result
        except Exception as e:
            logger.log_exception(e, f"executando {func.__name__}")
            raise
    return wrapper

def log_function_call_with_args(func):
    """Decorator para logar chamadas de função com argumentos"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            # Log dos argumentos (omitindo possíveis dados sensíveis)
            args_str = ", ".join([str(arg) for arg in args])
            kwargs_str = ", ".join([f"{k}=***" if 'password' in k.lower() or 'senha' in k.lower() or 'token' in k.lower() else f"{k}={v}" 
                                  for k, v in kwargs.items()])
            logger.debug(f"Iniciando {func.__name__}({args_str}{', ' if args_str and kwargs_str else ''}{kwargs_str})")
            
            result = func(*args, **kwargs)
            logger.debug(f"Concluído {func.__name__} com sucesso")
            return result
        except Exception as e:
            logger.log_exception(e, f"executando {func.__name__}")
            raise
    return wrapper