# 🎯 Jogo do Número Secreto | Secret Number Game

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

*Ler em outro idioma: [English version below](#en-english-version)*

---

## 🇧🇷 Versão em Português

### 📖 Sobre o Projeto
Este é um jogo interativo de linha de comando desenvolvido em Python onde o jogador deve adivinhar um número aleatório entre 1 e 100. O sistema conta com três níveis de dificuldade, dicas dinâmicas a cada rodada, validação completa de entradas e um ranking local (Top 3) que armazena os melhores resultados da sessão.

### ✨ Funcionalidades
* **Níveis de dificuldade:** Três modos disponíveis para o jogador escolher: Fácil (tentativas ilimitadas), Médio (10 tentativas) e Difícil (5 tentativas).
* **Geração aleatória:** Uso do módulo nativo `random` (`random.randint`) para sortear o número secreto a cada nova partida.
* **Dicas dinâmicas:** Feedback imediato indicando se o número secreto é maior ou menor que o palpite anterior, atualizando o texto da pergunta em tempo real.
* **Validação e tratamento de erros:** Uso de blocos `try-except` para impedir que entradas não numéricas quebrem o programa, além de verificação de intervalo (1 a 100) e validação das opções de menu.
* **Placar Top 3:** Registro das melhores pontuações da sessão ordenadas pelo menor número de tentativas, associado às iniciais do jogador (3 caracteres).
* **Loop de replay:** Opção ao final de cada partida para iniciar um novo jogo mantendo o histórico do placar ativo.

### 🚀 Como Executar
1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Clone este repositório ou baixe o arquivo `app.py`.
3. No terminal, navegue até a pasta do projeto e execute:

```bash
python app.py
```

---

<a id="en-english-version"></a>
## 🇺🇸 English Version

### 📖 About the Project
This is an interactive command-line game developed in Python where the player must guess a randomly generated number between 1 and 100. The application features three difficulty levels, dynamic hints after each turn, full input validation, and a local leaderboard (Top 3) that tracks the best scores during the session.

### ✨ Features
* **Difficulty levels:** Three modes available for the player to choose from: Easy (unlimited attempts), Medium (10 attempts), and Hard (5 attempts).
* **Random generation:** Uses Python's built-in `random` module (`random.randint`) to generate a new secret number every round.
* **Dynamic hints:** Immediate feedback indicating whether the secret number is higher or lower than the previous guess, updating the prompt text in real time.
* **Input validation & error handling:** Uses `try-except` blocks to prevent non-numeric inputs from crashing the application, alongside range checks (1 to 100) and menu option validation.
* **Top 3 Leaderboard:** Tracks the best session scores sorted by the fewest attempts, paired with the player's 3-letter initials.
* **Replay loop:** Option at the end of each match to play again while preserving the active leaderboard.

### 🚀 How to Run
1. Make sure you have **Python 3** installed on your machine.
2. Clone this repository or download the `app.py` file.
3. Open your terminal, navigate to the project folder, and run:

```bash
python app.py
```
