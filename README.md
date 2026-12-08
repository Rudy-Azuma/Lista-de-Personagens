# Português

## Lista de Personagens
Um programa simples que fiz para praticar, ele cria uma lista em `.txt` de personagens.

### Requisitos
É preciso ter instalado apenas o `python3`, não há necessidade de dependências.

### Executar
Para executar, abra o terminal na pasta onde estão os arquivos `main.py` e `ManipularLista.py`.
Depois execute o seguinte comando: `python3 main.py`.

### Funcionalidades

<img width="750" height="572" alt="Captura de tela de 2026-12-08 10-45-05" src="https://github.com/user-attachments/assets/5ddc872d-a38f-4cca-95f9-ddb4d178e9aa" />

#### Adicionar
Digitando `1` você pode adicionar um novo personagem à lista do arquivo `.txt`. Caso o arquivo `.txt` não exista, o programa cria um.

<img width="750" height="572" alt="image" src="https://github.com/user-attachments/assets/6f9eae70-5ded-43cc-9e20-e19a7c6c37aa" />

Depois o programa pergunta se você quer adicionar mais um, digitando `N` ou `n` ele volta para o menu do início, e digitando `S` ele pergunta novamente o nome do personagem.

#### Exibir
Digitando `2` você consegue exibir a lista dos personagens adicionados até agora.

<img width="750" height="896" alt="image" src="https://github.com/user-attachments/assets/3bb9a02c-aaeb-4d81-8963-81decf2a5fca" />

Depois ele pergunta se você quer exibir a lista, caso digite `n` ou qualquer outro caractere ele volta para o menu do início.
Caso escolha `S` ele te pergunta quantos personagens você quer exibir, se digitar `0` ele exibe todos. Depois de exibir ele volta para o menu inicial.

<img width="495" height="313" alt="image" src="https://github.com/user-attachments/assets/5614ad1d-fe7a-4b24-bb19-da6e5050600f" />

A opção `3` apenas fecha o programa.

### O que aprendi (principais pontos)
#### Ler e editar arquivos
Aprendi a ler e editar arquivos usando `with` e os comandos `r`, `w`, `a`, `r+`.
O `with` é melhor para manipular arquivos pois ele abre e já fecha o arquivo, impedindo que arquivos fiquem abertos caso eu esqueça de usar o `.close()` ou dê algum erro no código.

`r` — É usado para apenas ler os arquivos, usei ele para listar os personagens:
`with open('personagens.txt', 'r', encoding='utf-8') as personagens:`

`a` — É usado para adicionar algo. Usei na parte de adicionar um personagem, ele faz com que o novo personagem seja adicionado no fim do texto sem substituir nada:
`with open('personagens.txt', 'a', encoding='utf-8') as personagens:`

`w` — Se usa para escrever e substituir o que já tinha escrito.

`r+` — É usado para ler e escrever, dá para usar caso você queira ler um arquivo de texto e substituir uma parte específica daquele arquivo.


# English

## Character List
A simple program I made for practice. It creates a `.txt` file containing a list of characters.

### Requirements
Only Python 3 needs to be installed; no additional dependencies are required.

### Running the Program
To run the program, open a terminal in the folder containing the `main.py` and `ManipularLista.py` files.
Then run the following command: `python3 main.py`.

### Features

<img width="750" height="572" alt="Screenshot from 2026-12-08 10-45-05" src="https://github.com/user-attachments/assets/5ddc872d-a38f-4cca-95f9-ddb4d178e9aa" />

#### Add
Type `1` to add a new character to the `.txt` file. If the `.txt` file does not exist, the program creates one.

<img width="750" height="572" alt="image" src="https://github.com/user-attachments/assets/6f9eae70-5ded-43cc-9e20-e19a7c6c37aa" />

The program then asks whether you want to add another character. Type `N` or `n` to return to the main menu, or `S` to enter another character's name.

#### Display
Type `2` to display the list of characters added so far.

<img width="750" height="896" alt="image" src="https://github.com/user-attachments/assets/3bb9a02c-aaeb-4d81-8963-81decf2a5fca" />

The program then asks whether you want to display the list. If you type `n` or any other character, it returns to the main menu.
If you choose `S`, it asks how many characters you want to display. Enter `0` to display all of them. After displaying the list, the program returns to the main menu.

<img width="495" height="313" alt="image" src="https://github.com/user-attachments/assets/5614ad1d-fe7a-4b24-bb19-da6e5050600f" />

Option `3` simply exits the program.

### What I Learned (Main Takeaways)
#### Reading and Editing Files
I learned how to read and edit files using `with` and the file modes `r`, `w`, `a`, and `r+`.
The `with` statement is better for handling files because it opens the file and then closes it automatically. This prevents files from being left open if I forget to use `.close()` or if an error occurs in the code.

`r` — Used only to read files. I used it to list the characters:
`with open('personagens.txt', 'r', encoding='utf-8') as personagens:`

`a` — Used to append something to a file. I used it when adding a character. It adds the new character to the end of the text without replacing anything:
`with open('personagens.txt', 'a', encoding='utf-8') as personagens:`

`w` — Used to write to a file, replacing any content that was already there.

`r+` — Used to read and write. It can be useful when you want to read a text file and replace a specific part of it.
