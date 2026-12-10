# Pelas Ruas Que Andei
## Membros
* Andrew Feitosa dos Santos Bispo
* Camilla de Menezes Cardoso da Silva
* Felipe Alves Barbosa
* Isabel Emily de Araújo Pereira
* Lays Vitória Santana de Barros
* Tayná Rafaelly dos Santos

### Arquitetura do projeto
Dividimos o código em vários arquivos para manter a organização.
* cenas.py - Adiciona colisões das cenas e define a posição de cada item.
* enemy.py - Cria a classe inimigo com dois tipos: o que segue o jogador e o que patrulha. Faz também a colisão dos inimigos com as paredes. (acabou por não ser utilizado mas não tiramos do código.)
* player.py - Cria a classe jogador com a movimentação e o dano ao entrar em contato com o inimigo.
* settings.py - Armazena as principais configurações do jogo como as configurações básicas do jogador e do inimigo.
* window.py - Armazena as configutações da tela do jogo
* main.py - Faz o fluxo principal do jogo. 
* nome_fase.py - Coloca barreiras e itens dentro de cada cenário.
* fantasma.py - Faz as configurações dos fantamas da fase cruz do patrão
* classe_exemplo.py - Faz as guarda as configurações de cada classe

### Capturas de tela
#### Casa avó
#### Mapa
#### Mercado São José
#### Inventário
#### Compra do queijo
#### Cruz do patrão
#### Jardim botânico

### Ferramentas utilizadas
* pygame - Utilizado para montar o game loop, desenhar superfícies, gerenciar eventos e tratar colisões. 

### Divisão de tarefas
#### Andrew Feitosa dos Santos Bispo
* Confecção e implementação dos elementos visuais referentes aos coletáveis
* Confecção, implementação e adaptação dos spritesheets da personagem controlável
* Implementação de colisão nos ambientes
* Confecção de ambientes utilizados
* Implementação de coletáveis
#### Camilla de Menezes Cardoso da Silva
* Implementação da lógica de movimentação e natureza da personagem controlável
* Implementação da lógica de movimentação e natureza dos NPC's hostis
* Implementação do inventário e armazenamento dos coletáveis para interação com o ambiente
#### Felipe Alves Barbosa
* Composição, produção e implementação da trilha sonora
* Confecção de ambientes utilizados e imagens de interação (cutscenes)
* Lógica de colisão
* Implementação de coletáveis; interação de coletáveis com o ambiente
#### Isabel Emily de Araújo Pereira
* Implementação de ambientes externos
* Adaptação de estruturas de código pré-existentes para novos ambientes
* Implementação da lógica de movimentação e natureza de NPC's hostis na gameplay
#### Lays Vitória Santana de Barros
* Lógica de diálogo e visualização da interação com coletáveis
#### Tayná Rafaelly dos Santos
* Implementação de NPC's interativos por meio de diálogo

#### Problemas e erros
* Maior erro: Pouca modulação deixando o main muito bagunçado. Nós tivemos que parar os trabalhos para arrumar o main.
* A ideia inicial era muito grande, então tivemos dificuldade em fazer o jogo no tempo curto e tivemos que encurtar o jogo.
* A maior lição foi que a organização e a comunicação da equipe é essencial.
