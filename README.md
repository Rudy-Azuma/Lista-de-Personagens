# Português

## Lista de Personagens
Um programa simples que fiz para praticar, ele cria uma lista em .txt de personagens.

### Requisitos
É preciso ter instalado apenas o python3, não há necessidade de dependências.

### Executar
Para executar, abra o terminal na pasta onde estão os arquivos "main.py" e "ManipularLista.py".
Depois execute o seguinte comando: `python3 main.py`.

### Funcionalidades

<img width="750" height="572" alt="Captura de tela de 2026-12-08 10-45-05" src="https://github.com/user-attachments/assets/5ddc872d-a38f-4cca-95f9-ddb4d178e9aa" />

#### Adicionar
Digitando 1 você pode adicionar um novo personagem a lista.

<img width="750" height="572" alt="image" src="https://github.com/user-attachments/assets/6f9eae70-5ded-43cc-9e20-e19a7c6c37aa" />

Depois o programa pergunta se você quer adicionar mais um, digitando "N" ou "n" ele volta para o menu do inicio, e digitando "S" ele pergunta novamente o nome do personagem.

#### Exibir
Digitando 2 você consegue exibir a lista dos personagens adicionados até agora.

<img width="750" height="896" alt="image" src="https://github.com/user-attachments/assets/3bb9a02c-aaeb-4d81-8963-81decf2a5fca" />

Depois ele pergunta se você que exibir a lista, caso digite "n" ou qualquer outro caractere ele volta para o menu do inicio.
Caso escolha "S" ele te pergunta quantos personagens você quer exibir, se digitar 0 ele exibe todos. Depois de exibir ele volta para o menu inicial.

<img width="495" height="313" alt="image" src="https://github.com/user-attachments/assets/5614ad1d-fe7a-4b24-bb19-da6e5050600f" />

A opção 3 apenas fecha o programa.

### O que aprendi (principais pontos)
#### Ler e editar arquivos
Aprendi a ler e editar arquivos usando o _with_ e os comandos _r, w, a, r+_
O _with_ é melhor para manipular arquivos pois ele abre e já fecha o arquivo, impedindo que arquivos fiquem abertos caso eu esqueça de usar o `.close()` ou dê algum erro no código.

r- É usado para apenas ler os arquivos, usei ele para listar os personagens: `with open('personagens.txt', 'r', encoding='utf-8') as personagens:`

a- É usado para adicionar algo. Usei na parte de adicionar um personagem, ele faz com que o novo personagem seja adicionado no fim do texto sem substituir nada. `with open('personagens.txt', 'a', encoding='utf-8') as personagens:`

w- Se usa para escrever e substituir o que já tinha escrito.

r+- é usado para ler e escrever, da para usar caso você queira ler um arquivo de texto e substituir uma parte especifica daquele arquivo.
