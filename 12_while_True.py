# laço de repetição
while True:
    # menu
    print("1 - Calcular média de aluno")
    print("2 - Sair do programa")
    opcao = input("Opção desejada: ").strip()

    match opcao:
        case '1':
            aluno = input('Informe o nome do aluno: ').strip().title()
            nota1 = int(input('Informe a 1ª nota: '))
            nota2 = int(input('Informe a 2ª nota: '))
            media = (nota1+nota2)/2

            print(f'Média de {aluno} é {media:.2f}')

            if media >= 7:
                print(f'{aluno} está aprovado.')
            else:
                print(f'{aluno} está reprovado.')
            continue
        case '2':
            print('Programa encerrado.')
            break
        case _:
            print('Opção inválida.')
            continue