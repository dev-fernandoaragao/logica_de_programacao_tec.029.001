# TODO: Crie um program que receba do usuário o nome, a massa e
# a altura, e calcule seu IMC (Índice de Massa Corporal).
# Após mostrar o IMC, o programa deve informar de acordo com o
# valor do seu IMC:
# - IMC < 18.5: "Usuário está abaixo do peso"
# - IMC < 25: "Usuário está no peso ideal"
# - IMC > 30: "Usuário está acima do peso"
# - IMC < 35: "Usuário está obeso"
# - IMC < 40: "Usuário está com obesidade nível 2"
# - Se não estiver em nenhum dos casos acima:
# "Usuário está com obesidade mórbida"
# NOTE: imc = massa/(altura**2)

# entrada de dados

nome = input("Informe seu nome: ").title().strip()
massa = float(input("Informe a massa em kg: ").replace(",","."))
altura = float(input("Informe a altura em metros: ").replace(",","."))
imc = massa/(altura **2)

print(f"{nome}, seu IMC é {imc:.2f}")

# estrutura de decisão
if imc < 18.5:
    print(f"Você está abaixo do peso.")
elif imc < 25:
    print(f"Você está no peso ideal.")
elif imc < 30:
    print(f"Você está acima do peso.")
elif imc < 35:
    print(f"Você está obeso")
elif imc < 40:
    print(f"Você está com obesidade nível 2.")
else:
    print(f"Você está com obesidade mórbida.")