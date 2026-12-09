while True:
    print("1 - Calcular IMC")
    print("2 - Sair do programa")
    try:
        opcao = input("Opção desejada: ")

        match opcao:
            case "1":
                nome = input("Informe o nome: ").strip().title()
                massa = float(input("Informe a massa em kg: "))
                altura = float(input("Informe a altura em metros: "))
                imc = massa/(altura**2)

                print(f"Valor do IMC de {nome} é {imc:.2f}")
                continue
            case "2":
                break
            case _:
                print("Opção inválida")
                continue
    except Exception as e:
        print(f"Não foi possível calcular o IMC. {e}.")