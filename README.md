# 🎓 Vamos CinBora

> **Introdução à Programação 26.2 — Grupo 12**

Após um semestre inteiro enfrentando listas de exercícios, provas, APSs e inúmeras noites sem dormir, um estudante descobre que está preso dentro do Centro de Informática (CIn). Seu objetivo é simples: **ser aprovado e finalmente voltar para casa**.

Só que os professores mais temidos da graduação transformaram a aprovação em uma sequência de desafios. Para conquista-la, o aluno atravessará diferentes salas do CIn coletando palavras das disciplinas estudadas, desviando das palavras proibidas e sobrevivendo aos ataques dos professores.

---

## 📋 Sumário

- [Como jogar](#-como-jogar)
- [Regras principais](#-regras-principais)
- [Itens especiais](#-itens-especiais)
- [Fases](#-fases)
- [Arquitetura do projeto](#-arquitetura-do-projeto)
- [Bibliotecas, frameworks e ferramentas utilizadas](#-bibliotecas-frameworks-e-ferramentas-utilizadas)
- [Conceitos da disciplina aplicados](#-conceitos-da-disciplina-aplicados)
- [Desafios enfrentados](#-desafios-enfrentados)
- [Equipe](#-equipe)

---

## 🎮 Como jogar

### Requisitos

- Python 3.8+
- pygame

### Instalação e execução

```bash
# 1. Clone o repositório
git clone "https://github.com/JKSJ15/Vamos-CinBora"
cd Jogo-IP

# 2. Instale a dependência
pip install pygame

# 3. Execute o jogo
python main.py
```

### Controles

| Ação | Comando |
|------|---------|
| Mover o personagem | Teclado (teclas de direção) |
| Pausar o jogo | `ESC` ou clique na engrenagem |
| Navegar nos menus | Mouse ou Teclado (teclas de direção) |

No menu de pausa é possível continuar, reiniciar a partida ou voltar ao menu inicial.

---

## 📜 Regras principais

- O jogador começa com **3 corações (vidas)** para toda a campanha e tem **apenas 1 reinício por fase**.
- Cada fase tem palavras **permitidas** e **proibidas**.
- Coletar uma palavra **proibida** faz perder **1 vida**.
- Se todas as vidas acabarem e o reinício já tiver sido usado, o estudante ficará **preso no CIn para sempre** (tela de reprovação).
- É possível recuperar vidas coletando o item **coração**.
- As vidas restantes de uma fase são levadas para a seguinte.
- Concluindo as 3 fases, o jogador escapa do CIn sendo aprovado.

---

## ✨ Itens especiais

Além das palavras, surgem itens com efeitos temporários. Quando um novo efeito é ativado, ele **substitui o anterior**.

| Item | Efeito | Chance de surgimento |
|------|--------|:--------------------:|
| ❤️ Coração | Recupera 1 vida do jogador | 8% |
| ⚡ Raio | Aumenta a velocidade de queda dos itens em 80% por 4 s | 15% |
| ⏱️ Relógio | Reduz a velocidade de queda dos itens pela metade por 4 s | 5% |
| 👟 Sapato | Reduz a velocidade de movimentação do jogador pela metade por 4 s | 10% |

Além disso, cada palavra que cai tem **30% de chance** de ser proibida.

---

## 🏫 Fases

Cada fase começa com um diálogo com o professor da sala. Durante o desafio, o professor **aparece de tempos em tempos** (primeira aparição entre 6 e 10 s; as seguintes entre 12,5 e 20 s), avisa com um balão de **"Atenção!"** por 1 segundo e ataca por 10 segundos.

### Fase 1 — E2: O Andar das APSs

Ao chegar ao E2, o estudante encontra o primeiro guardião (Stefan). Nessa etapa, Stefan só dará a aprovação ao estudante se ele conseguir coletar portas lógicas suficientes para criar uma APS.

<img src="assets/imagens/fase1/inLobby_fase1.png" alt="lobby fase1" width="45%"> <img src="assets/imagens/fase1/inGame_fase1.png" alt="jogo fase1" width="45%">

- **Permitidas:** `AND`, `OR`, `NOT`, `XOR`, `NAND`, `NOR`
- **Proibidas:** `FLIP-FLOP`, `LATCH`, `MUX`, `DMUX`, `CLOCK`, `DECODER`
- **Objetivo:** coletar **10 portas lógicas** para completar a APS
- **Boss:** Stefan *(dificuldade: fácil)*
- **Ataque — lasers:** faixas da tela (horizontais ou verticais) ficam marcadas por 1 segundo e depois viram laser. Fique fora delas!

    <img src="assets/imagens/fase1/especialFase1.png" alt="especial guardiao1" width="45%"> 

### Fase 2 — Grad 5: O Desafio da Programação

O segundo guardião (Márcio) testa se você domina as estruturas básicas de programação. Nessa etapa, será necessário coletar comandos em python permitidos para resolver uma lista no dikastis.

<img src="assets/imagens/fase2/lobbyFase2.png" alt="lobby fase2" width="45%"> <img src="assets/imagens/fase2/inGame_fase2.png" alt="no jogo fase2" width="45%">

- **Permitidas:** `IF`, `ELSE`, `FOR`, `WHILE`, `DEF`, `PRINT`, `DICT`, `LIST`, `APPEND`
- **Proibidas:** `BREAK`, `NONE`, `GLOBAL`, `CONTINUE`, `SETS`, `EXIT`, `EXCEPT`, `CLASSES`
- **Objetivo:** coletar **20 comandos permitidos**, evitando os proibidos
- **Boss:** Márcio *(dificuldade: média)*
- **Ataque — paredes:** fileiras de palavras proibidas descem com um buraco para você passar.

  <img src="assets/imagens/fase2/especialFase2.png" alt="especial guardiao2" width="45%"> 

### Fase 3 — E1: A Saída Final

Diante da saída, surge o guardião final (Navin), que é bastante conhecido pela sua baixa taxa de aprovação. Nessa etapa, o objetivo é passar por todos os assuntos da disciplina, evitando as distrações do guardião que fará de tudo para reprovar o estudante.

<img src="assets/imagens/fase3/inLobby_fase3.png" alt="lobby fase3" width="45%"> <img src="assets/imagens/fase3/inGame_fase3.png" alt="jogo fase3" width="45%">

- **Permitidas:** `FUNCAO`, `INDUCAO`, `CONJUNTOS`, `ARITMETICA`, `RELACOES`, `REFLEXIVA`, `SIMETRICA`
- **Proibidas:** as palavras do próprio guardião
- **Objetivo:** coletar **30 palavras permitidas**, administrando os efeitos dos itens especiais
- **Boss final:** Navin *(dificuldade: difícil)*
- **Ataque — tiros:** palavras proibidas são arremessadas **na direção do jogador**.

    <img src="assets/imagens/fase3/especialFase3.png" alt="especial guardiao3" width="45%">

> *"Ninguém sai daqui sem provar que merece."*

### Final

### Vitória
Após derrotar o último guardião, as portas do CIn finalmente se abrem. O estudante corre para fora, respira aliviado e percebe que sobreviveu ao semestre.

**Você sobreviveu ao CIn!** 🎉

  <img src="assets/imagens/resumoFinal_vitoria.png" alt="tela resumo na vitoria" width="45%">

### Derrota
Infelizmente o estudante não conseguiu a desejada aprovação e ficou preso para sempre no Cin.

**Você ficará para sempre no Cin!**

  <img src="assets/imagens/resumoFinal_derrota.png" alt="tela resumo na derrota" width="45%">
  
---

## 🗂️ Arquitetura do projeto

O código foi dividido em arquivos e pastas de acordo com a responsabilidade de cada componente, facilitando a organização, a manutenção e a expansão.

```
├── main.py              # inicialização e fluxo principal do jogo
├── constantes.py        # configurações compartilhadas
├── classes/             # classes principais do jogo
├── itens/               # coletáveis especiais
├── estilo/              # construção gráfica de cenários e coletáveis
├── jogadores/           # representação gráfica dos personagens jogáveis
├── professores/         # representação gráfica dos professores
├── uteis/               # colisão, áreas de interação e áudio
└── assets/              # recursos externos (sons e imagens)
```

- **`main.py`** — cria os objetos, captura eventos do teclado e do mouse, atualiza a tela, controla as trilhas sonoras e gerencia os estados do jogo: tela inicial, escolha de personagem, execução da fase, pausa e telas de vitória/derrota.
- **`classes/`** — contém a classe **`Fase`**, que gerencia os cenários, os diálogos, a geração dos coletáveis, as colisões, os efeitos dos itens, as vidas e os objetivos. Também reúne as classes do jogador, das palavras, dos professores, das portas, dos cenários, das interfaces e das transições. O sistema de ataques dos bosses é tratado por **`AtaqueProfessor`**, com apoio de `Laser`, `Parede` e `PalavraArremessada`.
- **`itens/`** — classes dos quatro coletáveis (coração, raio, sapato e relógio), com movimentação, representação gráfica e área de colisão. Os efeitos sobre a jogabilidade são aplicados pela classe `Fase`.
- **`estilo/`, `jogadores/`, `professores/`** — separam a parte visual das regras do jogo.
- **`uteis/`** — verificação de colisões, áreas de interação e carregamento dos efeitos sonoros.
- **`assets/`** — trilhas sonoras e efeitos de áudio, além de capturas de tela In Game.
- **`constantes.py`** — centraliza tela, FPS, cores, velocidades, probabilidades, duração dos efeitos, palavras de cada fase, parâmetros dos ataques e diálogos dos professores.

### Orientação a objetos

Foi aplicada **herança** nas classes que compartilham funcionalidades de área de colisão e nos cenários dos desafios, que possuem uma classe-base com métodos gráficos reutilizados pelas classes de cada ambiente.

---

## 📚 Bibliotecas, frameworks e ferramentas utilizadas

| Biblioteca / Ferramenta | Uso |
|-------------------------|-----|
| **pygame** | Biblioteca principal: janela, renderização, eventos, sons e interface. É externa, instale com `pip install pygame`. |
| **random** | Comportamentos aleatórios: posição e tipo dos itens, sorteio dos ataques dos professores, tela inicial, tela de seleção de personagens e tela final (para efeitos visuais aleatórios). |
| **math** | Cálculos para efeitos visuais e animações: movimento das letras e interação com o mouse na tela inicial, cards de personagens, itens coletáveis, transições e efeitos da tela final (partículas e pulsação do título). |
| **Python 3** | Linguagem utilizada na construção do projeto. |
| **VS Code** | Principal IDE utilizada por todos os membros do grupo, sendo o ambiente de trabalho. |
| **WhatsApp** | Um dos principais meios de comunicação do grupo, sendo utilizado principalmente para comunicação e votações. |
| **Discord** | Utilizado algumas vezes para fazer chamadas com todos do grupo e alinhar o andamento do projeto. |
| **Claude e Gemini** | Utilizados principalmente na criação dos cenários e skins dos personagens. |
| **Mixkit, Kennedy e Pixabay** | Utilizados no manuseio e modificações dos sons do jogo. |
| **Git e Github** | Utilizados para o versionamento do código. |

---

## 🧠 Conceitos da disciplina aplicados

Foram utilizados quase todos os assuntos abordados ao longo da disciplina:

- **Funções** — divisão das responsabilidades em blocos menores e fáceis de manter.
- **Laços de repetição** — execução contínua das mecânicas (atualização da interface, controle das ações).
- **Estruturas condicionais** — escolha de estados das fases, coleta de palavras, entre outras ações.
- **Programação Orientada a Objetos** — classes e objetos para representar entidades, características e comportamentos.
- **Variáveis, estruturas de dados e POO.**

---

## 🛠️ Desafios enfrentados

- **Adaptação ao Git e GitHub:** a maioria dos membros tinha pouca experiência com repositórios, branches, commits e sincronização. A prática constante, as pesquisas e a colaboração superaram essa etapa.
- **Conflitos de merge:** com várias pessoas editando os mesmos arquivos, os conflitos eram comuns. O grupo passou a avisar previamente quando fazia modificações importantes, o que reduziu bastante o problema.

Como resultado, a equipe ganhou experiência em versionamento, resolução de conflitos, organização de tarefas e desenvolvimento colaborativo.

---

## 👥 Equipe

| Integrante | Função |
|------------|--------|
| Jakson, Lorenzo | Lógica de fases e de palavras |
| Fernando | Personalização e efeitos |
| João Hernandes | Cenários e skins |
| João Santana | Sons e correções de bugs |
