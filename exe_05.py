# TODO: exe_05.py
# Crie um programa em que o usuário possa cadastrar quantos
# usuários quiser, com os seguintes dados:
# - Nome
# - Idade
# - E-mail
# - CPF
# - Telefone
# Ao final, o programa exibe a lista com os dados dos usuários
# cadastrados.
# NOTE: BOM PROGRAMA!!! 🌕🌆


import os

usuarios = []
usuarios.sort()
for usuario in usuarios:
    print(usuario)

os.system("cls")
usuario['nome'] = input("Informe o nome: ").strip().title()
usuario['idade'] = int(input("Informe a idade: "))
usuario['email'] = input("Informe o e-mail: ").strip().lower()
usuario['cpf'] = input("Informe o CPF: ").strip()
usuario['telefone'] = input("Informe o telefone: ").strip()

for chave, valor in usuario.items():
    print(f"{chave.capitalize()}: {valor}")

os.system("cls")
while True:
    print("1 - Inserir novo nome")
    print("2 - Exibir lista")
    print("3 - Sair do programa")
    opcao = input("Opção desejada: ").strip()
    os.system('cls')
    match opcao:
        case "1":
            usuario = input("Informe o novo nome: ").strip().title()

            usuarios.append(usuario)

            os.system("cls")
            print("Usuário cadastrado com sucesso!")
            continue
        case "2":
            for i, usuario in enumerate(usuarios, start=1):
                print(f"{i}º usuario: {usuario}")
            continue
        case "3":
            break
        case _:
            print("Opção inválida.")
            continue