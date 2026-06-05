# Design Spec: Jogo da Velha (Tic-Tac-Toe) em Python

## 1. Visão Geral
Este documento especifica o design e arquitetura do jogo Jogo da Velha (Tic-Tac-Toe) desenvolvido em Python utilizando a biblioteca gráfica padrão `Tkinter`. O jogo contará com uma interface moderna no estilo Dark Mode, modos de jogo jogador contra jogador (local) e jogador contra computador, e uma IA com dois níveis de dificuldade (Fácil e Difícil).

## 2. Interface do Usuário (UI)
A janela principal será fixa de `400x550` pixels com fundo escuro.

### Componentes:
- **Painel de Configuração**: Opções para selecionar o modo de jogo (PvP vs PvE) e dificuldade da IA (Fácil vs Difícil). Contém um botão de Reiniciar (Reset).
- **Tabuleiro 3x3**: Composto de 9 botões grandes, planos, que mostram X ou O com cores contrastantes quando clicados.
- **Painel de Status e Placar**: Exibe mensagens como a vez do jogador atual, vitória ou empate, além de um placar persistente com vitórias de cada lado e empates.

## 3. Paleta de Cores (Moderno Escuro)
- **Fundo principal**: `#1E1E1E` (Cinza Escuro)
- **Casas do tabuleiro (vazias)**: `#2D2D2D` (Cinza Intermediário)
- **Casas do tabuleiro (hover)**: `#3D3D3D` (Cinza Mais Claro)
- **Símbolo X**: `#00E5FF` (Ciano / Azul Neon)
- **Símbolo O**: `#FF2D55` (Coral / Rosa Neon)
- **Texto e Placar**: `#E0E0E0` (Off-white)

## 4. Lógica de Jogo & Inteligência Artificial
- **Estrutura de Dados**: Lista de 9 strings para o estado do tabuleiro.
- **Verificação de Vitória**: Varre as 8 possíveis linhas/colunas/diagonais de 3 elementos.
- **Níveis de IA**:
  - **Fácil**: Escolha aleatória dentre os espaços vazios disponíveis.
  - **Difícil (Minimax)**: Algoritmo de decisão recursivo para escolher a jogada ótima que impede a vitória do jogador humano e busca a vitória da IA.
