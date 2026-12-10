# importa biblioteca
import os


# limpa terminal
os.system('cls')

# entrada de dados
nome = input('Informe seu nome: ').strip().title()
email = input('Informe seu e-mail: ').strip().lower()
cpf = input("Informe seu CPF: ").strip()

os.system('cls')

# saída de dados
print(f'Nome: {nome}')
print(f'E-mail: {email}')
print(f'CPF: {cpf}')