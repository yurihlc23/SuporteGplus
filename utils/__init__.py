# utils/__init__.py
from .rede import obter_ip_local_real
from .admin import verificar_senha, is_admin
from .logger import logger
from .decorators import log_function_call, log_function_call_with_args

__all__ = [
    'obter_ip_local_real', 
    'verificar_senha', 
    'is_admin',
    'logger',
    'log_function_call',
    'log_function_call_with_args'
]