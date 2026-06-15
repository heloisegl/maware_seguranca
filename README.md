# Keylogger Educacional - Demonstração para Segurança Computacional

Este projeto é uma ferramenta **exclusivamente educacional** construída para demonstrar o funcionamento de um Spyware (Keylogger) e como o sistema monitora entradas do teclado. Desenvolvido para apresentação ao vivo.

## 📁 Estrutura do Projeto

- `keylogger.py`: Arquivo principal contendo a lógica de captura de teclas, a simulação de exfiltração de dados (envio para servidor remoto) e a inicialização da interface de monitoramento.
- `visualizer.py`: Contém a classe `LogVisualizer`, responsável por construir a interface gráfica (GUI em Tkinter) que exibe o monitoramento das teclas em tempo real com estilo "hacker".
- `.venv/`: Diretório do ambiente virtual Python, contendo as configurações isoladas e as dependências (bibliotecas) do projeto.
- `requirements.txt`: Lista as dependências externas necessárias (ex: biblioteca `keyboard`).
- `log.txt`: Arquivo gerado dinamicamente onde as teclas interceptadas são salvas e lidas pela interface visual.

## 🛠️ Requisitos
- Python 3.8+ (Deve estar instalado no ambiente da sua **própria máquina** - sistema operacional host).
- Sistema Operacional: Windows / Linux / macOS
- (No Linux, pode ser necessário instalar o pacote `python3-tk` via gerenciador de pacotes da sua distro, como `sudo apt install python3-tk` caso o Tkinter não venha embutido no Python).

## ⚙️ Instalação e Configuração
Embora o Python precise estar instalado na máquina física, as dependências deste projeto ficam isoladas no **ambiente virtual**.

1. Abra o terminal na pasta raiz do projeto.
2. Ative o ambiente virtual:
   - **No Windows:**
     ```bash
     .\.venv\Scripts\activate
     ```
   - **No Linux/macOS:**
     ```bash
     source .venv/bin/activate
     ```
3. Instale as dependências (caso não estejam instaladas ainda):
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Como Executar a Demonstração
1. Prepare a tela do projetor e certifique-se de que o **ambiente virtual está ativado** (você deve ver `(.venv)` no início do prompt do terminal).
2. No terminal, execute o programa principal usando o Python instalado na sua máquina, mas rodando através das configurações do ambiente virtual:
   ```bash
   python keylogger.py
   ```
   *(No Linux pode ser necessário rodar com `sudo python keylogger.py` para ter permissão de ler os eventos do teclado)*
3. A janela **Monitor de Log - Keylogger Educacional** abrirá automaticamente.

## 🖥️ Exemplo de teste:
Divida a tela do projetor em duas partes:
- **Lado Esquerdo:** Bloco de Notas, navegador ou qualquer editor de texto.
- **Lado Direito:** A janela preta de Monitor do Keylogger.

Digite e observe no monitor o conteúdo escrito.

No terminal de fundo, você também verá periodicamente simulações do sistema "enviando pacotes" para um servidor remoto, demonstrando a exfiltração de dados que ocorreria em um cenário real de malware.

## 🛑 Como Encerrar
Para garantir que a sessão feche corretamente e adicione a assinatura de término no log, com o foco em qualquer janela, pressione a tecla **ESC três vezes seguidas**. 
O visualizador se fechará automaticamente e a captura será interrompida. O histórico da captura ficará salvo no arquivo `log.txt`.
