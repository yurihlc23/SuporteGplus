import logging
import os
import functools
from datetime import datetime
from colorama import Fore, Style, init

# Inicializar colorama para logs coloridos no console
init()

class CustomLogger:
    def __init__(self, name="SuporteGplus"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # Evitar logs duplicados
        if not self.logger.handlers:
            self.setup_logging()
    
    def setup_logging(self):
        # Criar diretório de logs se não existir
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        # Nome do arquivo de log com data
        log_filename = f"{log_dir}/suporte_gplus_{datetime.now().strftime('%Y%m%d')}.log"
        
        # Formato dos logs
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Handler para arquivo (todos os logs)
        file_handler = logging.FileHandler(log_filename, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        
        # Handler para console (apenas INFO e acima)
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Formatter colorido para console
        class ColorFormatter(logging.Formatter):
            def format(self, record):
                message = super().format(record)
                if record.levelno == logging.DEBUG:
                    return f"{Fore.CYAN}{message}{Style.RESET_ALL}"
                elif record.levelno == logging.INFO:
                    return f"{Fore.GREEN}{message}{Style.RESET_ALL}"
                elif record.levelno == logging.WARNING:
                    return f"{Fore.YELLOW}{message}{Style.RESET_ALL}"
                elif record.levelno == logging.ERROR:
                    return f"{Fore.RED}{message}{Style.RESET_ALL}"
                elif record.levelno == logging.CRITICAL:
                    return f"{Fore.RED}{Style.BRIGHT}{message}{Style.RESET_ALL}"
                return message
        
        console_handler.setFormatter(ColorFormatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%H:%M:%S'
        ))
        
        # Adicionar handlers ao logger
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def debug(self, message):
        self.logger.debug(message)
    
    def info(self, message):
        self.logger.info(message)
    
    def warning(self, message):
        self.logger.warning(message)
    
    def error(self, message, exc_info=False):
        self.logger.error(message, exc_info=exc_info)
    
    def critical(self, message, exc_info=False):
        self.logger.critical(message, exc_info=exc_info)
    
    def log_exception(self, exception, context=""):
        """Log de exceções com contexto"""
        context_msg = f" em {context}" if context else ""
        self.error(f"Exceção{context_msg}: {type(exception).__name__} - {str(exception)}", exc_info=True)

# Instância global do logger
logger = CustomLogger()

# Decorator para log de funções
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

# Decorator alternativo com argumentos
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