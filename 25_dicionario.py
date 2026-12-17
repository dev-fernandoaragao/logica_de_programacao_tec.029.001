import os


# declaração de dicionário
usuario = {
    'nome':"Alex Machado",
    'idade': 41,
    'email': "alex@gmail.com",
    'cpf': "123.456.789-12"
}

os.system("cls")

# exibe dado por dado
print(f"Nome: {usuario.get('nome')}")
print(f"Idade: {usuario.get('idade')} anos")
print(f"E-mail: {usuario.get('email')}")
print(f"CPF: {usuario.get('cpf')}")