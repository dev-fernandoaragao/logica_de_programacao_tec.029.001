import os


os.system("cls")

nome = input("Infome seu nome: ").strip().title()
idade = int(input("Infome sua idade"))
idade_minima = 0
filme = None

os.system("cls")

while True:
    print("Sala 1 - A roda Quadrada - Livre")
    print("Sala 2 - A Volta dos Que Não Foram - 12 anos")
    print("Sala 3 - Poeira em Alto Mar - 14 anos")
    print("Sala 4 - As Tranças do Rei Careca - 16 anos")
    print("Sala 5 - A vingança do Peixe Frito - 18 anos")
    sala = input("Informe a sala: ").strip()
    os.system ("cls")
    match sala:
        case "1":
            filme = "A Roda Quadrada"
            idade_minima = idade
        case "2":
            filme = "A Volta dos Que Não Foram"
            idade_minima = 12
        case "3":
            filme = "Poeira em Alto Mar"
            idade_minima = 14
        case "4":
            filme = "As Tranças do Rei Careca"
            idade_minima = 16
        case "5":
            filme = "A Vingança do Peixe Frito"
            idade_minima = 18
        case _:
            print("Sala inexistente")
            continue
    if idade >= idade_minima:
        print(f"Ingresso para {filme} liberado.")
        print("Tenha um bom filme! 🎞️")
        break
    else:
        print(f"Ingresso para {filme} proibido para {nome}.")
        print("Favor escolher outro filme.")
        continue

# TODO: exe_03.py
# Crie um programa para um cinema, onde o usuário informa o nome
# e a idade, e em seguida, limpa o terminal e exibe uma lista de
#5 filmes, suas respectivas salas e a classificação indicativa.
# O usuário deverá escolher a sala do filme desejado, e o program
# deverá imprimir o ingresso e encerrar, caso o usuário tenha a 
# idade mínima para ver o filme. Senão, o program deve bloquear
# a entrada do usuário e re-exibir o menu para que o mesmo possa
# escolher outro filme.