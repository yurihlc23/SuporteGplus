import subprocess
import tkinter as tk
from tkinter import messagebox

# Imports opcionais (não vão quebrar se rodar isolado sem utils)
try:
    from utils.logger import logger, log_function_call
except ImportError:
    import logging
    logging.basicConfig(level=logging.DEBUG)
    logger = logging.getLogger("checklist_rede")

    def log_function_call(func):
        return func


@log_function_call
def checklist_rede(e=None):
    """Executa verificação completa de rede incluindo status do IPv6"""

    def verificar_ipv6():
        """Verifica se o IPv6 está habilitado no sistema"""
        try:
            logger.debug("Verificando status do IPv6")
            resultado = subprocess.run(
                "netsh interface ipv6 show global",
                shell=True,
                capture_output=True,
                text=True,
                encoding="cp850"
            )
            ipv6_habilitado = "enabled" in resultado.stdout.lower()
            logger.debug(f"IPv6 habilitado: {ipv6_habilitado}")
            return ipv6_habilitado
        except Exception:
            logger.warning("Erro ao verificar IPv6", exc_info=True)
            return False

    try:
        logger.info("Iniciando checklist de rede")

        # Coletar informações básicas de rede
        logger.debug("Coletando informações de rede com ipconfig /all")
        resultado_ipconfig = subprocess.check_output(
            "ipconfig /all",
            shell=True,
            text=True,
            encoding="cp850"
        ).replace("\r", "").replace("\x00", "").strip()

        # Verificar status do IPv6
        ipv6_habilitado = verificar_ipv6()
        status_ipv6 = "IPv6: HABILITADO" if ipv6_habilitado else "IPv6: DESABILITADO"
        logger.info(status_ipv6)

        # Criar janela de resultados
        logger.debug("Criando interface gráfica para exibir informações de rede")
        root = tk.Tk()
        root.title("Informações de Rede Completa")
        root.geometry("900x650")

        # Frame principal
        main_frame = tk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Label com status do IPv6
        lbl_ipv6 = tk.Label(
            main_frame,
            text=status_ipv6,
            font=("Arial", 10, "bold"),
            fg="green" if ipv6_habilitado else "red"
        )
        lbl_ipv6.pack(pady=(0, 10))

        # Texto com scrollbar
        text_frame = tk.Frame(main_frame)
        text_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        text = tk.Text(
            text_frame,
            wrap=tk.WORD,
            font=("Courier", 9),
            yscrollcommand=scrollbar.set
        )
        text.pack(fill=tk.BOTH, expand=True)

        scrollbar.config(command=text.yview)

        # Adicionar resultados ao texto
        text.insert(tk.END, resultado_ipconfig)
        text.config(state=tk.DISABLED)

        # Botões
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(pady=(10, 0))

        btn_copy = tk.Button(
            btn_frame,
            text="Copiar Tudo",
            command=lambda: root.clipboard_append(resultado_ipconfig)
        )
        btn_copy.pack(side=tk.LEFT, padx=5)

        btn_close = tk.Button(
            btn_frame,
            text="Fechar",
            command=root.destroy
        )
        btn_close.pack(side=tk.LEFT, padx=5)

        logger.info("Checklist de rede exibido com sucesso")
        root.mainloop()

    except Exception as e:
        logger.error("Falha ao verificar informações de rede", exc_info=True)
        messagebox.showerror("Erro", f"Falha ao verificar informações de rede:\n{str(e)}")


# Se rodar diretamente o arquivo, chama a função principal
if __name__ == "__main__":
    checklist_rede()
