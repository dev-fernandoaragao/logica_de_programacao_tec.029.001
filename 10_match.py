x = float(input("Informe o valor de x: ").replace(',','.'))
y = float(input("Informe o valor de y: ").replace(',','.'))

# menu
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")
opcao = input("Opção desejada: ").strip()

match opcao:
    case "1":
        print(f"A soma dos números é {x+y}")
    case "2":
        print(f"A subtração dos números é {x-y}")
    case "3":
        print(f"A multiplicação dos números é {x*y}")
    case "4":
        print(f"A divisão dos números é {x/y}")
    case _:
        print("Opção inválida")