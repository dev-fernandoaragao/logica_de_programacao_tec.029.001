# TODO: exe_03.py
# Crie um programa para um cinema, onde o usuário informa o nome
# e a idade, e em seguida, limpa o terminal e exibe uma lista de
#5 filmes, suas respectivas salas e a classificação indicativa.
# O usuário deverá escolher a sala do filme desejado, e o program
# deverá imprimir o ingresso e encerrar, caso o usuário tenha a 
# idade mínima para ver o filme. Senão, o program deve bloquear
# a entrada do usuário e re-exibir o menu para que o mesmo possa
# escolher outro filme.


# importa biblioteca
import os

# limpa terminal
os.system('cls')

# entrada de dados
nome = input('Informe seu nome: ').strip().title()
idade = int(input("Informe sua idade: "))

print(f"Nome: {nome}")
print(f"Idade: {idade}")

# limpa terminal
os.system('cls')

# Menu
print("1 - Pacto")
print("2 - A última cartada")
print("3 - O Código")
print("4 - Apolo 11")
print("5 - Interestelar")
opcao = input("Opção desejada: ").strip()