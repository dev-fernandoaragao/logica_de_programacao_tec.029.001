import os


# lista de dicionários
usuarios = [
    {
        'nome': "Fulano",
        'idade': 18
    },
    {
        'nome': "Cicrano",
        'idade': 25
    },
    {
        'nome': "Beltrano",
        'idade': 30
    }
]

os.system("cls")

for usuario in usuarios:
    for chave, valor in usuario.items():
        print(f"{chave.capitalize()}: {valor}")
    print(f"\n{'-'*40}\n")