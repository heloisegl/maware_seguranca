import tkinter as tk
from tkinter import scrolledtext
import threading
from pathlib import Path


class LogVisualizer:
    """
    Interface Gráfica (GUI) para visualizar o log em tempo real.
    Responsabilidade Única: Ler o arquivo log.txt e exibir na tela atualizando periodicamente.
    """

    def __init__(self, log_filepath: str, stop_event: threading.Event):
        """
        Inicializa o visualizador.

        Args:
            log_filepath: Caminho para o arquivo log.txt
            stop_event: Evento usado pelo keylogger para avisar que a janela deve fechar.
        """
        self.log_filepath = Path(log_filepath)
        self.stop_event = stop_event
        self.last_content = ""
        self.root = None
        self.text_area = None

    def build_ui(self):
        """Constrói os elementos visuais da janela do Tkinter."""
        self.root = tk.Tk()
        self.root.title("Monitor de Log - Keylogger Educacional (Demonstração ao Vivo)")
        self.root.geometry("900x700")
        self.root.configure(bg="#000000")  # Fundo preto estilo terminal

        # Desabilita o fechamento da janela pelo botão 'X' (Obrigatório no Requisito 5)
        self.root.protocol("WM_DELETE_WINDOW", self._disable_event)

        # Faixa vermelha de aviso acadêmico no topo
        warning_label = tk.Label(
            self.root,
            text="[DEMONSTRAÇÃO ACADÊMICA - APENAS PARA SALA DE AULA]",
            fg="#FF0000",
            bg="#000000",
            font=("Courier New", 14, "bold")
        )
        warning_label.pack(pady=(10, 5))

        # Container para o log
        frame = tk.Frame(self.root, bg="#000000")
        frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)

        # Área de texto do Log com Scrollbar embutido
        self.text_area = scrolledtext.ScrolledText(
            frame,
            bg="#000000",
            fg="#00FF00",  # Verde hacker
            font=("Courier New", 12),
            state=tk.DISABLED,
            wrap=tk.WORD,
            insertbackground="#00FF00",
            bd=0, highlightthickness=0
        )
        self.text_area.pack(expand=True, fill=tk.BOTH)

        # Instrução de como parar na base
        footer_label = tk.Label(
            self.root,
            text="Pressione ESC 3x para encerrar a captura.",
            fg="#888888",
            bg="#000000",
            font=("Courier New", 10)
        )
        footer_label.pack(pady=5)

    def _disable_event(self):
        """Impede o fechamento manual da janela pelo botão X."""
        pass

    def refresh_log(self):
        """
        Lê o arquivo de log e atualiza a interface a cada 0.3 segundos (300 ms).
        """
        # Se o keylogger principal acionou o evento de parada, destruímos a janela.
        if self.stop_event.is_set():
            if self.root:
                self.root.destroy()
            return

        try:
            if self.log_filepath.exists():
                content = self.log_filepath.read_text(encoding="utf-8")

                # Só atualiza a tela se houve mudança (para não piscar a interface)
                if content != self.last_content:
                    self.last_content = content

                    self.text_area.config(state=tk.NORMAL)
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(tk.END, content)
                    self.text_area.see(tk.END)  # Rola para o final automaticamente
                    self.text_area.config(state=tk.DISABLED)
        except Exception:
            # Ignora erros de leitura simultânea durante concorrência de I/O
            pass

        # Agenda a próxima atualização em 300 milissegundos
        if self.root:
            self.root.after(300, self.refresh_log)

    def run(self):
        """Inicia o loop principal da janela."""
        self.build_ui()
        self.refresh_log()  # Primeira chamada para iniciar o loop de monitoramento
        self.root.mainloop()