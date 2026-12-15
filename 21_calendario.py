import calendar
import os


os.system("cls")

while True:
    print("1 - Consultar calendário")
    print("2 - Sair do program")
    opcao = input("Informe a opção desjada: ").strip()
    match opcao:
        case"1":
            ano = int(input("Informe o ano: "))
            mes = int(input("Informe o número do mês desejado: "))

            os.system("cls")
            if mes <= 12 or mes >= 1:
                print(calendar.month(ano,mes))
            else:
                print("Número do mês inválido!")
            continue
        case "2":
            break