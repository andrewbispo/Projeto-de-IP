# Pelas Ruas Que Andei

## Sua avó está em algum lugar por aí. Procure-a pelas ruas do Recife.

### Autores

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
* Implementação da progressão e conclusão da história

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
<img width="1344" height="948" alt="Captura de tela 2026-12-10 214726" src="https://github.com/user-attachments/assets/a034909c-8b1e-4e1e-b2db-d89c9ef27aa1" />
<img width="1044" height="682" alt="Captura de tela 2026-12-10 214753" src="https://github.com/user-attachments/assets/19a09cbe-d43c-45a2-b669-81014cfedb56" />

#### Mapa
<img width="1136" height="891" alt="Captura de tela 2026-12-10 215006" src="https://github.com/user-attachments/assets/69cb37f7-ce2b-4e0f-9b63-aecbcab2df9b" />

#### Mercado São José
<img width="1493" height="864" alt="Captura de tela 2026-12-10 215038" src="https://github.com/user-attachments/assets/dceb2f6f-a2e7-472d-8649-4c7a83379d4b" />

#### Inventário
<img width="750" height="610" alt="Captura de tela 2026-12-10 215059" src="https://github.com/user-attachments/assets/1e6460d9-cf79-4cac-8a2c-85ce8edea72f" />

#### Cruz do patrão
<img width="1496" height="978" alt="Captura de tela 2026-12-10 215853" src="https://github.com/user-attachments/assets/e81ccc07-5f18-4b54-990f-e4a96923d1ff" />

#### Jardim botânico
<img width="1499" height="844" alt="Captura de tela 2026-12-10 215801" src="https://github.com/user-attachments/assets/256151dc-646c-461c-a870-f120eb46304f" />

### Ferramentas utilizadas
* pygame - Utilizado para montar o game loop, desenhar superfícies, gerenciar eventos e tratar colisões. 
* github - Usado para o versionamento e repositório do jogo.

### Conceitos aprendidos em sala de aula e onde foram utilizados
* Função - Foi usada em diversas ocasiões, como por exemplo na main.py onde utilizamos a função carregar_fonte().
* For - Usado dentro da propria função carregar_fonte() entre outros usos.
* If e else - Utilizado por exemplo no if pergaminho is not none.
* Dicionários - sprites_inventario usado na main é um dicionário.
* Listas - dialogos_pendentes usado também na main é uma lista.

#### Problemas e erros
* Maior erro: Pouca modulação deixando o main muito bagunçado. Nós tivemos que parar os trabalhos para arrumar o main.
* A ideia inicial era muito grande, então tivemos dificuldade em fazer o jogo no tempo curto e tivemos que encurtar o jogo.
* A maior lição foi que a organização e a comunicação da equipe é essencial.
